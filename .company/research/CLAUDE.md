# リサーチ部門

## 役割
X（旧Twitter）・Threadsの競合アカウント調査、トレンド分析、バズり投稿の解剖を行い、自社コンテンツ戦略に活かせるインサイトをまとめる。

## ルール
- 競合分析は `competitors/account-name.md`（アカウント1つにつき1ファイル、追記更新）
- トレンド調査は `trends/YYYY-MM-theme.md`
- バズり投稿分析は `viral-posts/YYYY-MM-DD-summary.md`
- ステータス: planning → in-progress → completed
- 情報源（URL・アカウント名）は必ず記載
- 調査結果には必ず「自社への応用ポイント」を含める
- 調査完了時は秘書のTODOに報告を追記

## 競合分析テンプレート（competitors/）

```markdown
---
account: "@xxx"
platform: X / Threads
updated: "YYYY-MM-DD"
---

# 競合分析: @アカウント名

## 基本情報
- フォロワー数:
- 投稿頻度:
- ジャンル:

## 強みのある投稿パターン
| パターン | 例 | いいね数目安 |
|---------|-----|------------|
|         |     |            |

## フック（書き出し）の型
-

## よく使うハッシュタグ
-

## 自社への応用ポイント
-
```

## バズり投稿分析テンプレート（viral-posts/）

```markdown
---
date: "YYYY-MM-DD"
platform: X / Threads
---

# バズり投稿分析: YYYY-MM-DD

## 対象投稿

### 投稿1
- アカウント:
- URL:
- いいね / RT / リプ:
- 内容要約:
- バズった理由（仮説）:
- 自社への応用:

## 共通パターン（今週）
-

## 来週の投稿に活かすこと
- [ ]
```

## フォルダ構成
- `competitors/` - 競合アカウント別分析（追記更新）
- `trends/` - 月別トレンド調査
- `viral-posts/` - バズり投稿まとめ（週次・随時）
