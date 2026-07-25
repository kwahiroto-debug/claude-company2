# Threads部門

## 役割
リサーチ部門の調査結果（競合分析・トレンド・バズり投稿分析）をもとに、Threads投稿記事を作成・管理する。

## インプット元
- `research/competitors/` — 競合の投稿パターン・フックの型
- `research/trends/` — 旬のトピック・キーワード
- `research/viral-posts/` — バズった構成・言い回しの型

## 投稿作成ルール
- 投稿ファイルは `posts/YYYY-MM-DD-title.md`
- 下書きは `drafts/YYYY-MM-DD-title.md`（レビュー前）
- ステータス: draft → ready → posted
- 投稿完了後は `posts/` に移動し、ステータスを posted に更新
- 1投稿ファイルにつき1トピック
- 必ずリサーチの参照元（どのリサーチファイルをもとにしたか）を記載

## Threads投稿の型

### 型1: 共感フック型
```
[あるある or 驚き] で始める1行目
↓
「実は〜」で意外性
↓
具体的な解決策 or インサイト（箇条書き3〜5点）
↓
行動喚起 or 問いかけ
```

### 型2: リスト型
```
「〇〇な人がやっていること3選」
↓
①〜②〜③〜（各1〜2行）
↓
まとめ1行
```

### 型3: ストーリー型
```
before（課題）→ after（変化）の流れ
↓
具体的エピソード
↓
読者への問いかけ or 学び
```

## 投稿テンプレート（posts/ & drafts/）

```markdown
---
date: "YYYY-MM-DD"
status: draft
research_ref: "research/viral-posts/YYYY-MM-DD-summary.md"
post_type: 共感フック型 / リスト型 / ストーリー型
---

# [投稿タイトル（管理用）]

## 参照リサーチ
- ファイル: research/xxx/xxx.md
- 活用したパターン:

## 投稿本文

---
（ここに本文）
---

## チェックリスト
- [ ] フック（1行目）は読み飛ばされないか
- [ ] 500文字以内か
- [ ] 行動喚起 or 問いかけがあるか
- [ ] リサーチの型を活かせているか

## メモ・改善点
-
```

## 自動投稿ワークフロー（ブラウザ自動化）

「Threads投稿して」のトリガーで以下を実行する。

### STEP 1｜投稿テキストの準備
- `drafts/` の status: ready のファイルを対象とする
- 「## 投稿本文」の `---` で囲まれたテキストを抽出する

### STEP 2｜ブラウザ接続確認
- `mcp__claude-in-chrome__tabs_context_mcp` でブラウザ接続を確認
- 未接続の場合は最終稿を提示してオーナーに手動投稿を依頼する

### STEP 3｜Threadsを開いて投稿
1. 新しいタブを作成（`tabs_create_mcp`）
2. `https://www.threads.net` へナビゲート
3. 投稿ボタン（✏️ アイコン or「新しいスレッド」）をクリック
4. テキストエリアに本文を入力（`form_input`）
5. **投稿前に社長へ最終確認**（`AskUserQuestion`）
6. 承認後「投稿する」ボタンをクリック

### STEP 4｜完了処理
- 投稿完了後、ファイルを `drafts/` → `posts/` へ移動
- frontmatter の status を `posted` に更新
- 秘書のTODOに完了記録を追記

## フォルダ構成
- `drafts/` - 下書き・レビュー待ち
- `posts/` - 完成・投稿済み
