---
name: n-stencil-ui
description: >-
  Apply the 型と彩 (N案, n-stencil, n-stencil-ui) design to a Web UI only when the user requests this design by name. Use indigo, yellow, and cream with asymmetric cut shapes and soft color fields for meaningful groups. Expand the selected record where it sits, separate existing form sections by meaning, and connect existing metrics to their breakdowns using text and color. Exclude other named designs and general requests for Japanese, Okinawan, floral, colorful, yellow, or government UI.
license: MIT
compatibility: Plain HTML/CSS, optionally JavaScript for existing interactions. Offline, with no external services or fonts.
metadata:
  source: "YanTKYS/design-lab n-stencil (15th comparison design, N案)"
  version: "0.3.1"
---

# 型と彩（N案）UI を適用する

紅型の型紙と色差しに着想した独自デザイン。対角二隅を丸めた輪郭で意味のある情報をまとめ、生成りの境界で読む順を作る。選んだ記録は元の位置で開く。

## 使う場面

「型と彩」「N案」「n-stencil」「n-stencil-ui」のいずれかをデザインとして明示された一覧・フォーム・集計。一般的な沖縄風・和風・花柄・黄色系・行政UIや、ほかのデザインを求める依頼では使わない。紅型の伝統文様、実在の作品の再現、公式意匠とは称さない。

## 手順

1. 対象画面の目的、既存の情報のまとまり、操作順を調べる。データ、保存、URL、検証、IME、キーボード、フォーカス、既存の明暗モードを保つ。
   - 依頼された範囲に含まれる画面・共通部品（ヘッダー・ナビなど）・ダイアログと、空・読み込み中・エラーなどの状態を、作業の前に洗い出す。範囲の外へは広げない。範囲内で適用しないものは、理由を報告する。
2. [規則と部品の判断表](references/design-principles.md) を読み、既存の章・選択・指標に色面を割り当てる。小さい設定欄は無理に分けない。
3. [トークン](assets/tokens.css) を既存のテーマの仕組みに取り込み、CSS は対象画面にスコープする。既存のデザインを標準のまま残す。置き換えは明示された場合に行い、切替のUIは依頼された場合に作る。切替を依頼されたら標準を初期値とし、選択の保存と既存の明暗モードを保つ。
   - 独立適用の検証を明示的に依頼された場合は、検証用ブランチでデザインを置き換え、PR で現行画面と比較できる。正式採用はレビュー後に判断し、依頼のない切替 UI や検証画面の恒久的な複製は作らない。
4. [画面の型](references/patterns.md) の必要な部品を既存のマークアップとフレームワークに合わせる。[花枝](assets/flower.svg) は任意で一か所に使い、狭幅で重なる場合は省略する。取り込んだコード・素材の MIT 著作権表示と許諾文（同梱の `LICENSE`）をアプリの配布物に残す。

## 自己点検と報告

- 洗い出した画面・共通部品・ダイアログ・状態に、元のデザインのままの取り残しがない（適用しないものは理由を報告に書く）。
- 375px・中間幅・1280pxで、話題ごとの輪郭と読む順が残る。値・選択・現在地・エラーは文字、枠、操作の状態でも分かる。強制カラーで確認する。
- 並べ替え・絞り込み・ページ移動で選択と詳細、共有URLが矛盾しない。既存の折りたたみを使うなら、表示と `aria-expanded` が一致する。操作後にフォーカスを失わない。
- 適用した部品、アプリに合わせた変更、使わなかった部品とその理由、参照したファイル、検証の幅と操作、未確認事項を報告する。
