---
name: jp-ui-ux
description: "Japanese UI design intelligence: the layer ui-ux-pro-max does not cover. Use when designing, building, or reviewing interfaces for Japanese users — Japanese font pairings and font stacks, text composition rules (line height, characters per line, kinsoku line breaking, punctuation), Japanese form conventions (postal code, furigana, address order, IME Enter, confirmation screens), and Japanese UI copy (politeness levels, error wording). Searchable local data: 20 font pairings, 21 text rules, 20 form rules, 14 copy rules."
---

# JP UI/UX — 日本語UIデザイン

ui-ux-pro-max の日本語レイヤー。あちらには日本語フォントの組み合わせが74組中1組、日本語UXルールが141件中1件しかない。本スキルはその穴を、検索できるローカルデータで埋める。

## When to Apply

日本語ユーザーを対象にする画面の設計・実装・レビュー全般。特に：
- 日本語フォントの選定とフォントスタック
- 本文・見出しの文字組み（行間、行長、禁則、約物）
- 日本式フォーム（郵便番号、住所、フリガナ、電話番号、確認画面）
- 日本語UI文言（丁寧さ、エラー文、ボタン文言）

配色やスタイル選定そのものは ui-ux-pro-max 側の領分。本スキルは日本語の層だけを上書き・追加する。

## Rule Categories by Priority

| Priority | Category | Domain | Key Checks |
|----------|----------|--------|------------|
| 1 | 文字組み | `jp-text` | 行間1.7〜1.9、1行35〜45字、禁則有効・break-all禁止、見出し字間マイナス禁止 |
| 2 | フォーム作法 | `jp-forms` | ラベル常時表示、郵便番号1欄＋自動入力、IME確定Enter対策、確認画面 |
| 3 | フォント | `jp-typography` | OS標準＋Webフォントのスタック、実在ウェイトのみ、数字は桁揃え |
| 4 | 表記統一 | `jp-text` / `jp-copy` | 数字半角＋桁区切り、日付＋曜日、長音省略なし |
| 5 | 文言 | `jp-copy` | ボタンは動詞、丁寧さ統一、エラーの主語はシステム |

全項目の納品前チェックは `references/jp-pro-rules.md`。

## Running the search tool

```bash
python scripts/search.py "<query>" --domain <domain>
```

- ドメイン：`jp-typography`（フォント組み合わせ）、`jp-text`（文字組み・表記）、`jp-forms`（フォーム）、`jp-copy`（文言）。省略時は全ドメイン検索。
- クエリは日本語でも英語でもよい。2〜5語、1つの意図に絞る。
- Python 3、標準ライブラリのみ、外部通信なし。

## Workflow

1. **プロダクトを判定する**：種別（業務アプリ／EC／メディア／公的 等）、対象ユーザー（年齢層、ITリテラシ）、スタック。
2. **土台を決める**：ui-ux-pro-max があれば `--design-system` の結果（配色・スタイル）を土台にする。無ければ既定の配色で進め、日本語レイヤーだけ本スキルで決める。
3. **日本語レイヤーを適用する**：優先順位の順に検索して上書きする。
   ```bash
   python scripts/search.py "業務アプリ ゴシック" --domain jp-typography
   python scripts/search.py "行間 禁則" --domain jp-text
   python scripts/search.py "郵便番号 住所" --domain jp-forms
   ```
4. **納品前チェック**：`references/jp-pro-rules.md` を上から通す。

## If a search returns 0 results

1. クエリを短くして1回だけ引き直す。
2. それでも無ければ、チェックリストの既定値を「データベースのマッチではなく既定値」と明示して使う。検索結果があったように見せない。

## Notes

- 本スキルは ui-ux-pro-max のデータを含まない。併用が前提で、向こうの検索結果と矛盾したら日本語の層については本スキルを優先する。
- フォント名・CSS値は実在確認済みのものだけを収録している。新しいフォントを足すときは実在とウェイト構成を確認してからにする。
