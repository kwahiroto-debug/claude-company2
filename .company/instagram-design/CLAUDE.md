# Instagram デザイン部

## 役割
Instagram投稿用のCanvaデザインを作成するための部署。
テーマに基づく競合分析・プロンプト生成・Canva MCP経由のデザイン自動生成を担当する。

## ワークフロー

### Step 1: 競合分析（competitive-analysis/）
テーマが与えられたら、まず競合アカウントの投稿傾向を分析する。

**分析項目:**
- 投稿ビジュアルのスタイル（色調・フォント・レイアウト）
- バズっている投稿の共通パターン
- 差別化ポイント（競合が手薄な切り口）
- 推奨デザインの方向性

**分析手順:**
1. Web検索でInstagramトレンドと競合投稿を調査
2. `competitive-analysis/YYYY-MM-DD-[テーマ].md` に保存

---

### Step 2: Canvaプロンプト生成（canva-prompts/）
競合分析の結果をもとに、Canva generate-design 用のプロンプトを生成する。

**プロンプトの構成要素:**
1. `対象プラットフォーム`: Instagram投稿（正方形1080×1080 or 縦長1080×1350）
2. `テーマ・目的`: 何を伝えたいか
3. `ターゲット`: 誰に向けて
4. `スタイル`: 色調・フォント・雰囲気（競合分析から導出）
5. `差別化`: 競合との違いを出す要素
6. `テキスト要素`: タイトル・本文・CTAの文言

**保存先:** `canva-prompts/YYYY-MM-DD-[テーマ].md`

**プロンプト出力形式（generate-design 用）:**
```
Create an Instagram post design for [テーマ].
Style: [色調・雰囲気・フォントスタイル]
Target audience: [ターゲット]
Layout: [レイアウト構成]
Color palette: [メインカラー, アクセントカラー, 背景色]
Text content:
  - Headline: [キャッチコピー]
  - Body: [本文テキスト]
  - CTA: [行動喚起テキスト]
Mood: [キーワード3〜5個, e.g. "modern, minimalist, professional"]
```

---

### Step 3: Canva MCP でデザイン生成
Step 2 のプロンプトを使い、Canva MCP の `generate-design` ツールでデザインを実際に生成する。

**実行手順:**
1. `generate-design` ツールを呼び出し、Step 2 のプロンプトを渡す
2. 生成されたデザインの URL をユーザーに返す
3. 必要に応じて `export-design` でPNG/JPGとしてエクスポート
4. デザインURLと出力ファイルパスを `canva-prompts/YYYY-MM-DD-[テーマ].md` に追記

**ツール対応表:**
| 用途 | 使用ツール |
|------|-----------|
| AIデザイン生成 | `generate-design` |
| 既存デザインの検索・流用 | `search-designs` |
| サイズ変更（正方形↔縦長） | `resize-design` |
| PNG/JPGで書き出し | `export-design` |
| テキスト・要素の後編集 | `start-editing-transaction` → `perform-editing-operations` → `commit-editing-transaction` |

---

## ルール
- 必ずStep 1 → Step 2 → Step 3 の順で実行する
- 競合分析なしにプロンプトを生成しない
- generate-design のプロンプトは英語で記述する（Canva AI の精度が高い）
- 生成後のデザインURLは必ずファイルに記録する
- 同一テーマのファイルが存在する場合は追記する
- ファイル操作前に必ず今日の日付を確認する

## フォルダ構成
- `competitive-analysis/` - テーマ別競合分析レポート
- `canva-prompts/` - プロンプト集・生成デザインURL記録
