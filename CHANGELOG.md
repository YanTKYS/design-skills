# 変更履歴

配布版ごとの、利用者に関係する変更をまとめます。新しい版が上です。版の付け方は README の「[版（バージョン）](README.md#版バージョン)」を、詳しい議論と確認の記録は各 Issue・プルリクエストを見てください。

## [Unreleased]

## [0.3.2] - 2026-12-30

### Added

- Release に、全 Skill のフォルダーをまとめた ZIP（`design-skills-vX.Y.Z.zip`）を添付。[Issue #47](https://github.com/YanTKYS/design-skills/issues/47)

### Fixed

- 折本・二色刷り・汀線・標示盤で、トークンを `:root` からテーマのルートへ移すと、中間・狭い幅の余白や列幅の切り替えが効かない問題を修正。[Issue #45](https://github.com/YanTKYS/design-skills/issues/45)
- 糸の交点の狭幅の表で、`hidden` で閉じた詳細行を掲載例の CSS が再表示する問題を修正。
- 折本の面に `box-sizing: border-box` を指定し、リセット CSS のないアプリでも中間の幅で1段4面に収まるようにした。
- 糸の交点の掲載例で、狭い幅では見出しの模様を省いて見出しの幅を戻し、選択欄にもエラーの太枠を付け、スクロールバーなどの配色をテーマの中だけ暗い地に合わせた。

### Changed

- 糸の交点は、ほかの6つと同じく「糸の交点」「okinawa-thread」の名前を挙げた依頼だけで使う書き方に統一。「沖縄テーマ」だけの依頼では使わない。
- 7種類の適用手順と自己点検、導入ガイドに、依頼された範囲の画面・共通部品・ダイアログ・例外状態を先に洗い出し、適用しないものは理由を報告する旨を追記。
- 御庭・型と彩に、濃色の面で明るい枠へ切り替えるフォーカスの CSS 例を追加。

## [0.3.1] - 2026-12-01

### Fixed

- 二色刷り・汀線・標示盤の表で、閉じた詳細行を掲載例の CSS が再表示する問題を修正。
- 糸の交点の狭幅例で、静的な見出しだけを隠し、既存の並べ替え操作を表示できるようにした。
- 折本・二色刷り・汀線・標示盤のフォーカス例と汀線のタブ・二択の選択表示を、適用中のテーマ内に限定。

## [0.3.0] - 2026-12-01

### Added

- 御庭（`m-courtyard-ui`）と型と彩（`n-stencil-ui`）を正式配布に追加。各 Skill に適用手順・デザイン規則・最小パターン・トークン・任意の自作 SVG・MIT 許諾文を同梱。公用車点検台帳と市民講座の申込の固定見本は design-lab に追加。[Issue #27](https://github.com/YanTKYS/design-skills/issues/27)
- 御庭・型と彩の独立適用実績を README に追加し、7種類・8件の適用先 PR と各検証版を掲載。[Issue #29](https://github.com/YanTKYS/design-skills/issues/29)

### Changed

- 御庭は閲覧画面の主題と参照値、グラフ・表の判別、印刷時の装飾を補足。型と彩は3章以上の配色、タブの選択、警告・検証結果の示し方を補足。
- 7種類の適用手順に、明示的な独立適用検証ではブランチでデザインを置き換え、PR のレビュー後に採用を判断できる旨を追記。

## [0.2.0] - 2026-11-25

### Added

- 5つの Skill すべてに、別のセッションによる独立した適用の実績（README の「検証の状況」）。[since PR #9](https://github.com/YanTKYS/since/pull/9)（折本）、[devlog PR #32](https://github.com/YanTKYS/devlog/pull/32)（汀線）、[clock PR #35](https://github.com/YanTKYS/clock/pull/35)（標示盤）を追加。
- 5つの `SKILL.md` に共通の進め方：既存のアプリには現行のデザインを標準のまま残し、選べる追加のテーマとして試す（依頼のない切替の UI は作らない）。Skill のコード・素材を取り込むときは MIT の著作権表示と許諾文をアプリの配布物にも残す。使わなかった部品とその理由を報告する。
- 汀線（`k-shoreline-ui`）：まとまりに分かれた閲覧の一覧（見出しを陸、内容を海）と、既存のタブ・二択の選択の表し方（`patterns.md` の 10）。

### Changed

- 標示盤（`l-signage-ui`）：ドット文字を任意にした。時計・タイマーなど数値そのものを読ませる主な表示や頻繁に変わる値には普通の数字を使い、同じ数値を二重に見せない。主な数値を一律に琥珀にしない。
- 折本（`h-prime-ui`）：数値を比べる面で、主な数値と共通の操作の位置をそろえる。`clip-path` の傾きでフォーカスの枠が切れないよう、余白を取って Tab で確かめる。中間の幅の読む順を明確にした。
- 汀線（`k-shoreline-ui`）：曲線を省くときは、そのための余白・背景も外す。CSS 変数は定義してから使う。
- 4つの Skill の `design-principles.md` の「原本から変えた値」を、今の値とその根拠（コントラスト）の表にした。

## [0.1.0] - 2026-11-23

初回の配布版。

### Added

- 5つの Skill：糸の交点（`okinawa-thread-ui`）、折本（`h-prime-ui`）、二色刷り（`j-risograph-ui`）、汀線（`k-shoreline-ui`）、標示盤（`l-signage-ui`）。
- MIT License。リポジトリ直下と各 Skill のフォルダーに `LICENSE`、`SKILL.md` に `license: MIT`。
- 配布内容の検査（`scripts/validate-skills.py`、GitHub Actions）：YAML の frontmatter、参照ファイル、README の掲載、`LICENSE` の一致。
- README：Claude Code・Codex への導入（Bash・PowerShell）と更新のしかた、適用の実績、版の付け方。全 Skill の `metadata.version` を `0.1.0` にそろえた。

### Fixed

- UI の例の不具合：表示の重なり（汀線の右の列）、コントラスト（折本の「詳細を閉じる」、標示盤の並べ替えの矢印）、入力欄（必須の `required`、糸の交点の幅とテーマの範囲）、汀線のグラフ（0期間・1期間）。

[Unreleased]: https://github.com/YanTKYS/design-skills/compare/v0.3.2...HEAD
[0.3.2]: https://github.com/YanTKYS/design-skills/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/YanTKYS/design-skills/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/YanTKYS/design-skills/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/YanTKYS/design-skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/YanTKYS/design-skills/releases/tag/v0.1.0
