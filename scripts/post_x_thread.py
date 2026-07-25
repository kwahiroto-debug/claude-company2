#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, io
# Windows CP932 端末でも UTF-8 で出力
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
"""
X (Twitter) スレッド自動投稿スクリプト

Usage:
  python post_x_thread.py .company/x/posts/2026-05-18-xxx.md
  python post_x_thread.py .company/x/posts/xxx.md --dry-run   # 内容確認のみ

依存ライブラリのインストール:
  pip install playwright
  python -m playwright install chromium
"""

import asyncio
import sys
import re
import argparse
from pathlib import Path


# ──────────────────────────────────────────────
# マークダウンパーサー（.company/x/posts 形式）
# ──────────────────────────────────────────────

def parse_post_file(filepath: str) -> list[str]:
    """
    会社フォーマットの投稿ファイルからツイートテキストを抽出する。

    対応フォーマット:
      【ツイートN】見出し
      ```
      ツイート本文
      ```
    """
    text = Path(filepath).read_text(encoding="utf-8")
    tweets = []

    # コードブロック内のツイート本文を抽出
    pattern = r"【ツイート\d+[^】]*】[^\n]*\n```\n(.*?)\n```"
    for match in re.finditer(pattern, text, re.DOTALL):
        content = match.group(1).strip()
        if content:
            tweets.append(content)

    return tweets


# ──────────────────────────────────────────────
# X 投稿ロジック（Playwright）
# ──────────────────────────────────────────────

async def post_to_x(tweets: list[str], dry_run: bool = False) -> None:
    try:
        from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout
    except ImportError:
        print("Playwright が未インストールです。インストールします...")
        import subprocess
        subprocess.run([sys.executable, "-m", "pip", "install", "playwright"], check=True)
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
        from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout

    # 投稿内容を表示
    print(f"\n{'='*50}")
    print(f"投稿するスレッド（{len(tweets)}ツイート）")
    print(f"{'='*50}")
    for i, t in enumerate(tweets, 1):
        print(f"\n[ツイート{i}]")
        print(t)
        print(f"({'─'*40} {len(t)}文字)")

    if dry_run:
        print("\n[DRY RUN] 投稿はスキップされました。")
        return

    print("\nブラウザを準備中...")

    async with async_playwright() as p:
        browser = None
        page = None

        # ① 既存Chromeセッションへ接続を試みる（--remote-debugging-port=9222 で起動済みの場合）
        for port in [9222, 9223, 9224]:
            try:
                browser = await p.chromium.connect_over_cdp(f"http://localhost:{port}")
                context = browser.contexts[0]
                page = await context.new_page()
                print(f"✓ 既存Chromeセッションに接続（port {port}）")
                break
            except Exception:
                continue

        # ② 失敗した場合はPlaywright専用の永続セッションで起動
        if page is None:
            print("既存セッションに接続できません。ブラウザを新規起動します...")
            playwright_data = Path.home() / ".playwright-x-session"
            playwright_data.mkdir(exist_ok=True)
            print(f"✓ Playwrightセッションを使用: {playwright_data}")

            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(playwright_data),
                headless=False,
                args=["--start-maximized"],
            )
            page = await context.new_page()
            browser = None  # launch_persistent_context では browser オブジェクトなし

        try:
            # X投稿画面へ
            await page.goto("https://x.com/compose/post")
            await page.wait_for_load_state("domcontentloaded")
            await page.wait_for_timeout(2500)

            # ログイン確認
            if "login" in page.url.lower() or "signin" in page.url.lower():
                print("\n⚠  Xにログインしていません。ブラウザでログインしてください。")
                input("ログイン完了後、Enterを押してください: ")
                await page.goto("https://x.com/compose/post")
                await page.wait_for_timeout(3000)

            # 各ツイートを入力
            for i, tweet_text in enumerate(tweets):
                print(f"\nツイート {i+1}/{len(tweets)} を入力中...", end="", flush=True)

                # フィールドを待機・クリック
                selector = f'[data-testid="tweetTextarea_{i}"]'
                try:
                    await page.wait_for_selector(selector, timeout=8000)
                except PlaywrightTimeout:
                    print(f"\n⚠  tweetTextarea_{i} が見つかりません。スキップします。")
                    continue

                field = page.locator(selector)
                await field.click()
                await page.wait_for_timeout(150)

                # 既存テキストを全選択してから入力
                # keyboard.insert_text() は input イベントを発火し React の状態を正しく更新する
                await page.keyboard.press("Control+a")
                await page.wait_for_timeout(100)
                await page.keyboard.insert_text(tweet_text)
                await page.wait_for_timeout(300)

                # ハッシュタグのオートコンプリートを閉じる
                if "#" in tweet_text:
                    await page.keyboard.press("Escape")
                    await page.wait_for_timeout(200)

                # 文字数確認
                content = await field.inner_text()
                print(f" {len(content)}文字 ✓")

                # 次のツイートフィールドを追加（最後のツイート以外）
                if i < len(tweets) - 1:
                    add_btn = page.locator('[data-testid="addButton"]')
                    await add_btn.click()
                    await page.wait_for_timeout(800)

            # 最終確認
            print(f"\n{'='*50}")
            print("✓ 全ツイートの入力が完了しました！")
            print("ブラウザで内容を確認してください。")
            print(f"{'='*50}")
            confirm = input("\n投稿しますか？ (yes/no): ").strip().lower()

            if confirm == "yes":
                post_btn = page.locator('[data-testid="tweetButton"]')
                await post_btn.click()
                await page.wait_for_timeout(3000)
                print("✓ 投稿完了！")
            else:
                print("投稿をキャンセルしました。")

        finally:
            input("\nEnterを押してブラウザを閉じます...")
            if browser is not None:
                await browser.close()
            else:
                await context.close()


# ──────────────────────────────────────────────
# エントリーポイント
# ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="X (Twitter) スレッド自動投稿",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("file", help="投稿マークダウンファイル (.company/x/posts/*.md)")
    parser.add_argument("--dry-run", action="store_true", help="内容確認のみ（投稿しない）")
    args = parser.parse_args()

    tweets = parse_post_file(args.file)
    if not tweets:
        print(f"エラー: {args.file} からツイートを抽出できませんでした。")
        print("フォーマット: 【ツイートN】見出し の後に ``` ``` ブロック")
        sys.exit(1)

    asyncio.run(post_to_x(tweets, dry_run=args.dry_run))


if __name__ == "__main__":
    main()
