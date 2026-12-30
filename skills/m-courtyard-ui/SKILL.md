---
name: m-courtyard-ui
description: >-
  Apply the 御庭 (M案, m-courtyard, m-courtyard-ui) design to a Web UI only when the user requests this design by name. Use a cream work surface framed by vermilion posts and a fine brass rule, supporting one primary subject with related information on either side. On narrow screens read the subject first, then its labeled references. Supports ledgers and details, forms with aligned sections, and existing summary screens with one meaningful primary metric. Exclude other named designs and general requests for Okinawan, Japanese, government, courtyard, or red-themed UI.
license: MIT
compatibility: Plain HTML/CSS, optionally JavaScript for existing interactions. Offline, with no external services or fonts.
metadata:
  source: "YanTKYS/design-lab m-courtyard (14th comparison design, M案)"
  version: "0.3.2"
---

# 御庭（M案）UI を適用する

首里城の御庭の敷き瓦と中央の通り道に着想した独自デザイン。中心の主題を左右の関連情報で支え、作業面を枠と軸で整える。対象の選択や現在地は文字、枠、操作の状態でも伝える。

## 使う場面

「御庭」「M案」「m-courtyard」「m-courtyard-ui」のいずれかをデザインとして明示された一覧・詳細、フォーム、集計。一般的な沖縄風・和風・行政UIや、ほかのデザインを求める依頼では使わない。建物の再現、首里城の公式意匠、文化を代表するデザインとは称さない。

## 手順

1. 対象画面の目的と既存部品を調べる。データ、保存、URL、検証、IME、キーボード、フォーカス、既存の明暗モードを保つ。
   - 依頼された範囲に含まれる画面・共通部品（ヘッダー・ナビなど）・ダイアログと、空・読み込み中・エラーなどの状態を、作業の前に洗い出す。範囲の外へは広げない。範囲内で適用しないものは、理由を報告する。
2. [規則と部品の判断表](references/design-principles.md) を読み、主題がある画面では、それを支える既存の情報を選ぶ。詳細・手順・集計のない画面にも適用できる。
3. [トークン](assets/tokens.css) の値を既存のテーマの仕組みへ取り込み、対象の画面にスコープする。既存のデザインを標準のまま残す。置き換えは明示された場合に行い、切替のUIは依頼された場合に作る。切替の依頼があれば標準を初期値とし、選択の保存と既存の明暗モードを保つ。
   - 独立適用の検証を明示的に依頼された場合は、検証用ブランチでデザインを置き換え、PR で現行画面と比較できる。正式採用はレビュー後に判断し、依頼のない切替 UI や検証画面の恒久的な複製は作らない。
4. [画面の型](references/patterns.md) から必要なものを対象の部品とフレームワークに合わせる。[瓦の図形](assets/courtyard.svg) は背景用の任意素材。重なるなら縮小または省略する。取り込んだコード・素材の MIT 著作権表示と許諾文（同梱の `LICENSE`）をアプリの配布物に残す。

## 自己点検と報告

- 洗い出した画面・共通部品・ダイアログ・状態に、元のデザインのままの取り残しがない（適用しないものは理由を報告に書く）。
- 375px・中間幅・1280pxで主題、番号や期限、後続の操作が読める。狭い幅は主題が先で、選択行と詳細が近い。DOM・Tab の順を確かめる。
- 開閉・絞り込み・並べ替え後もフォーカスが残るか自然な位置へ移る。濃色ヘッダーのリンクやボタンを通常・ホバー・フォーカスで読める。強制カラーでも選択・エラー・現在地を文字と枠で判別できる。
- 適用した部品、アプリに合わせた変更、使わなかった部品とその理由、参照したファイル、検証の幅と操作、未確認事項を報告する。
