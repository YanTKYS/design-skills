# design-skills v0.3.0 独立評価

評価対象は配布タグ `v0.3.0` の全7種類。Skill 作成・適用を担当したセッションとは別に、新規の GPT Astra 評価セッションが配布フォルダーと既存の適用結果を精読した。報告の編集と糸の交点の補助実測は、リリース準備を担当したスレッドで行った。判定の基準は、既存アプリの情報と操作を保ちながら、そのデザインを選んだ理由が画面に残るかどうかである。[評価したコミット `c156f440b9c437c9f73ddaed2fd22b6fa922c28a`](https://github.com/YanTKYS/design-skills/tree/c156f440b9c437c9f73ddaed2fd22b6fa922c28a) · [評価依頼 #33](https://github.com/YanTKYS/design-skills/issues/33)

## 結論

**7種類の設計と配布方法は維持し、操作に影響する CSS の掲載例を限定的に改善することを推奨する。** 過去8件には、文書のタイトルを識別子にする、少数の記録だけを縦組みにする、時計の主表示には通常の数字を使うなど、適用先の仕事に合わせて規則を選んだ実例がある。どの部品を省けるかが配布資料から読めることが、別アプリに移せる理由である。

保守で優先したいのは、閉じた詳細に Tab が入る例と、狭幅で既存のソート操作が隠れる例の2件。複数テーマを併用する場合のフォーカス枠にも、適用範囲を誤りやすい例がある。いずれも現行タグの CSS と特定のマークアップを組み合わせて再現した。過去8件の成功はそれぞれの検証版・画面に限られ、`v0.3.0` を8件に再適用した実績ではない。[検証版と作者による固定見本](https://github.com/YanTKYS/design-skills/blob/v0.3.0/README.md#検証の状況)

## どの画面にどの Skill が向くか

| Skill・配布資料 | 何をどう読ませるか | 適用先で選ぶこと・省けること | 独立例で分かった範囲／現行版で未確認の用途 |
| --- | --- | --- | --- |
| [糸の交点](../skills/okinawa-thread-ui/SKILL.md) | 格子帯と二重罫で章を区切り、項目名と値の縦軸をそろえる。文書一覧、台帳、メタデータの多い画面向き。 | 題名も識別子になる。長文には明るい読書面を使え、見出しの模様・集計を省ける。 | 文書管理とニュースで別の詳細導線を保てた。既存ソート付き表では狭幅の例に条件が付く（後述）。 |
| [折本](../skills/h-prime-ui/SKILL.md) | 少数の対象を右から左へ一面ずつ読む。DOM の先頭は広幅で右端、狭幅で上。二群の入力には見開きが使える。 | 長い名前や多数件は横組み、比較する数値は水平にそろえる。短いダイアログに見開きは不要。 | 経過日数の一覧で件数による切替が成立。複雑な見開きフォームの移植は未確認。 |
| [二色刷り](../skills/j-risograph-ui/SKILL.md) | 青に文字・罫・操作・エラーを集める。ピンクを消しても選択が分かるかで、網点・影・版ずれの使い方を判断できる。 | 案内・小規模な台帳やボード向き。密な一覧では装飾を減らし、業務にない集計を足さない。 | 表のない試験用カンバンに適用できた。本番の操作・タッチ・エラー導線はこの例から評価できない。 |
| [汀線](../skills/k-shoreline-ui/SKILL.md) | 見出しと内容、選択と詳細など、対をなす領域を陸・海の面でつなぐ。 | 日付別の履歴や照会に向く。右ペイン、等高線、推移曲線は必要な場合だけ。狭幅では面だけでも関係を示せる。 | 日別の閲覧一覧に転用できた。右ペインを伴う実務台帳や時系列グラフの独立適用は未確認。 |
| [標示盤](../skills/l-signage-ui/SKILL.md) | 暗い盤面を区画に分け、現在地・主操作を琥珀と文字で示す。少数の状態を見分ける監視・進行画面向き。 | ドット文字は任意。時計の主値は普通の数字、大量件数は通常の表や棒を使う。明所で長時間読む用途は実環境を見て判断する。 | 時計・タイマーで既存の明暗設定と共存。複数手順の入力、件数目盛り、明所での長時間利用は未確認。 |
| [御庭](../skills/m-courtyard-ui/SKILL.md) | 主題と照合値を中央と両脇に置く。狭幅では主題から読む。選択対象のある台帳・レポート向き。 | 全件表示では従来順と枠を使える。値の再掲を避け、瓦は余白や印刷条件に応じて外せる。 | 自治体別レポートで主題と参照値の関係が見えた。現行の重複回避の指針で小画面の密度がどれだけ改善するかは未測定。 |
| [型と彩](../skills/n-stencil-ui/SKILL.md) | 意味の異なる章を色面と対角二隅の輪郭で分け、選択元と詳細、指標と内訳の対応を保つ。 | 設定・申込・集計向き。追加の章は生成りでよく、短い入力に章や手順を増やす必要はない。花枝も任意。 | 単一 HTML の既存タブ・表・ダイアログに適用できた。複数画面でのテーマ継承、一覧展開と共有 URL の同期は未確認。 |

例えば同じ照会一覧でも、日付とその配下の記録を追うなら汀線、一件を番号・期限と照合するなら御庭、種類の異なる情報群を行き来するなら型と彩を選ぶ理由がある。装飾を置く余地の少ない画面でも、この情報の関係を判断基準にできる。

## 8件の独立適用から分かること

どの事例も、依頼で対象を指定して資料を読ませたもの。下表の操作・テスト結果は当時の実装者とレビューの記録である。今回の評価では差分・説明・レビューと入手できた保存画像を照合した。画像で確認できる配置や重なりと、実行を要する保存・入力・画面遷移を区別した。

| 適用先・実装環境・検証版 | 採用した特徴と適用先での判断 | 当時の確認と、判断を要した点 |
| --- | --- | --- |
| [markdown-library #11](https://github.com/YanTKYS/markdown-library/pull/11) · Codex · 糸の交点 `0.1` | 一覧・詳細・エディタの外観を変更。格子・章と項目の軸を採り、番号の代わりに題名を置いた。個別詳細 URL を保ち、長文欄は全幅、本文とプレビューは明るい面にした。 | 1280/375px の比較画像8枚。検索、詳細から戻る、コピー、入力エラー、生成 Markdown の一致を報告。変換イベントによる確認までで実機 IME は未確認。 |
| [okinawa-watch #12](https://github.com/YanTKYS/okinawa-watch/pull/12) · Codex · 糸の交点 `0.1` | ニュース一覧に見出し・罫・値の軸を適用。元記事へのリンクを維持。レビュー後、期限の状態をタイトル直下へ移し、狭幅で先に読めるようにした。 | 固定データ20件、375/1280px、URL 履歴・閲覧位置とフォーカス復帰、記事 JSON 一致を報告。修正後の375px画像でタイトルと状態が同時に見える。元記事遷移・取得失敗は模擬応答。 |
| [since #9](https://github.com/YanTKYS/since/pull/9) · Mistral Vibe Code · 折本 `0.1.0` | 標準を残す追加テーマ。少数・短名の記録だけ縦組み、日数と操作は横書き。入力ダイアログを保ち、テーマ保存を記録データから分離。 | Chromium で少数・多数・狭幅、編集・バックアップ復元を確認。レビュー後に日数とボタンの位置をそろえ、傾けた面でフォーカス枠が欠けない余白を確認。現在の指針に反映済み。 |
| [kanban #18](https://github.com/YanTKYS/kanban/pull/18) · Mistral Vibe Code · 二色刷り `0.1` | 試験用の `iKanbanPilot.html` に選択テーマを追加。青の罫・件数札、ピンクのカード影と見出しの版ずれを使い、既存の横スクロールとドラッグ処理を維持。 | 構文・DOM・CSS の静的確認。レビューはブラウザーでのテーマ保持・件数・ドラッグ確認を求めた。PR に画面画像とその追試結果は見当たらず、8件の中でも視覚と操作の根拠が少ない。 |
| [devlog #32](https://github.com/YanTKYS/devlog/pull/32) · Mistral Vibe Code · 汀線 `0.1.0` | 追加テーマで日付とカードを陸・海の面に割り当て、ノート本文・タブ・フィルターを維持。詳細ペインを新設せず、テーマ選択だけ別に保存。 | 既存テスト・ビルド、Chrome で幅変更・切替・再読込・ハッシュと絞り込みの保持を報告。比較画像5枚のうち375pxはフィルターまで。未定義の罫線変数と狭幅に残る曲線は適用先 CSS の指摘で、現行 Skill には変数と装飾余白の扱いを明記。 |
| [clock #35](https://github.com/YanTKYS/clock/pull/35) · Mistral Vibe Code · 標示盤 `0.1.0` | 時計・タイマーの追加テーマ。盤面と琥珀の現在地を採り、主値を白の通常数字にした。初案のドット表示は残り時間の重複とステータスとの重なりを生じ、削除。 | 修正前後の保存画像で重なりの解消を確認。実装者は Chromium で計測中の切替・保存復元・旧データを確認。高頻度の主値にドットを使わない方針と MIT 文の同梱は現行資料に反映済み。 |
| [okinawa-dx-report #5](https://github.com/YanTKYS/okinawa-dx-report/pull/5) · Claude Code · 御庭 `0.3.0-dev` | 検証ブランチで外観を置換。市別の主題を市名、参照値を団体コード・類型とし、全市表示では既存指標を保った。印刷時は瓦を省略。 | Chromium 1280/768/375px で市切替・URL 履歴・比較表の絞り込みとソート、A4 PDF の前後9頁を報告。画像では375pxで主題が先に読める一方、類型の再掲で台帳が高くなる。既存の印刷・重複・全件表示の判断は現行資料に反映済み。 |
| [proxypac #11](https://github.com/YanTKYS/proxypac/pull/11) · Claude Code · 型と彩 `0.3.0-dev` | 検証ブランチで設定・テスト画面を置換。既存タブと編集ダイアログを保ち、3章目を生成りにした。警告と PASS/FAIL は章の面から独立した文字・枠で示す。 | 1280/768/375px、タブの矢印操作、ダイアログの焦点復帰、入力エラー、PAC・JSON の前後一致を報告。保存画像22枚で編集面と現在地を照合。章・タブ・警告色で迷った点は現行資料に反映済み。実機プロキシの試験は範囲外。 |

糸の交点の2例では「詳細は行の直下」という判断表の記述をそのまま採らず、文書の固有 URL と元記事への入口を優先できた。これは配布資料を読むエージェントが既存の業務に合わせて選べた実績である。御庭・型と彩の検証に使った正本は両方とも指針補足前の `81b96d1`。旧版で生じた迷いは現在の本文と照合し、後続版での効果は未測定として扱った。[糸の交点の判断表](../skills/okinawa-thread-ui/references/design-principles.md#必ず守る規則) · [旧5種の改善 #24](https://github.com/YanTKYS/design-skills/pull/24) · [御庭・型と彩の補足 #30](https://github.com/YanTKYS/design-skills/pull/30)

画像は当時の変更箇所に対応するものを用いた。例えば時計は修正前後の同一状態、市別レポートは同じ市の広幅・狭幅、設定画面は編集と回帰テストを照合した。いずれも保存時点の表示である。[時計・修正前](https://github.com/YanTKYS/clock/blob/1512199db98a95ef3330ebebe589fc45cda812f0/docs/screenshots/issue-34/signage-timer-running.png) · [時計・修正後](https://github.com/YanTKYS/clock/blob/5d8b292437338541db92960cecc1d52bb6ecfc64/docs/screenshots/issue-34/signage-timer-running.png) · [市別レポート・狭幅](https://github.com/YanTKYS/okinawa-dx-report/blob/cbffc433f10cc6415548fc6582dae81f52ec7ef0/docs/verification/courtyard/after-sp-city-focus.png) · [設定画面の保存画像](https://github.com/YanTKYS/proxypac/tree/683e1e51805151c9d682960021c6fc98bc1011f3/verification/n-stencil-ui)

## 現行の掲載例で再現したこと

### 1. 閉じた詳細行が表示され、Tab 操作で中に入る

二色刷り・汀線・標示盤で、適用先が詳細を DOM に残して `<tr hidden>` で閉じる場合に起きる。各 Skill のトークンと `patterns.md` の CSS を読み込み、表に開閉ボタン（`aria-expanded="false"`）、詳細行（各例のクラスと `hidden`）、詳細内のボタン、表の後のボタンを順に置いた。汀線は表を `.k-work.has-rows` 内に置いた。開閉ボタンにフォーカスして Tab を1回押した結果は次の通り。[二色刷り L245](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/j-risograph-ui/references/patterns.md#L245) · [汀線 L128](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/k-shoreline-ui/references/patterns.md#L128)・[L300](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/k-shoreline-ui/references/patterns.md#L300) · [標示盤 L292](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/l-signage-ui/references/patterns.md#L292)

| 幅 | 二色刷り | 汀線 | 標示盤 |
| --- | --- | --- | --- |
| 375px | 詳細内へ | 詳細内へ | 詳細内へ |
| 850px | 表の後へ | 表の後へ | 表の後へ |
| 1280px | 表の後へ | 詳細内へ | 表の後へ |

詳細内へ移った条件では、行の計算済み `display` は `block` で、閉じた状態の説明と表示が食い違った。行そのものを DOM から取り除く方式ではこの条件は成立しない。既存の開閉処理を維持できるよう、表示規則を開いた行に限るのが小さい修正である。配布物内にも先例がある。[折本の `:not([hidden])`](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/h-prime-ui/references/patterns.md#L78) · [御庭の非表示規則](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/m-courtyard-ui/references/patterns.md#L29)

### 2. 糸の交点で、狭幅にすると既存のソートボタンが見えなくなる

観測地点2件の架空の表を用意し、列見出しに既存の並べ替えボタンを置いた。糸の交点のトークンと狭幅例を適用すると、1280px・600px ではボタンの中心をポインターで指せた。599px・375px では `thead` が1×1px、クリップ領域がゼロになり、同じ判定が失敗した。Tab と Enter は全幅で機能し、見えないままソート順が変わった。視覚とキーボードのどちらで操作しても現在位置がつかみにくくなる。[狭幅で見出し全体を隠す規則 L135–145](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/okinawa-thread-ui/references/patterns.md#L135-L145)

見出しが静的な表には現在の例を使える。見出しに操作があるときはその列を残すか、同じ既存操作を表示したまま表をスクロールできる形を選ぶ、と例に一言添える価値がある。二色刷りには、並べ替え可能な列と現在の並べ替え状態を区別する例がある。[二色刷りの狭幅例](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/j-risograph-ui/references/patterns.md#L233-L239)

### 3. 追加テーマのフォーカス規則が標準テーマに及ぶ

折本の例で、標準ボタンとテーマ内ボタンを一つずつ置いた。既存の `:focus-visible { outline: 2px dotted blue }` の後に配布例のフォーカス規則を読み込むと、標準側にも葡萄色3pxの枠が付いた。トークンだけをテーマのルートに限定して同じ順で読むと、標準側は変数を参照できず、Tab 移動時の計算値が `outline-style: none`、`box-shadow: none` になった。テーマ内には枠が出る。[折本の規則 L163](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/h-prime-ui/references/patterns.md#L163)

本文はテーマの CSS をスコープするよう指示しており、since の実装もそれに従っている。同じ詳細度で後から例を読む場合の転記リスクなので、テーマを併用する場合はセレクタもルート内に置く、と例のそばで示せば足りる。二色刷り・汀線・標示盤にも同形のセレクタがあることを静的に確認した。フォーカス枠の上書きを実測したのは折本である。[二色刷り L185](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/j-risograph-ui/references/patterns.md#L185) · [汀線 L199](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/k-shoreline-ui/references/patterns.md#L199) · [標示盤 L226](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/l-signage-ui/references/patterns.md#L226)

## 配布・検証環境と今後の判断

- **配布単位。** 全7種類の `SKILL.md`、設計原則、パターン、アセット、README、CHANGELOG、検査コードを確認した。各フォルダーに MIT 許諾文と必要なローカル素材があり、システムフォントを使う。標示盤のドット描画 JS は任意。既存の保存・検証・URL・フォーカスを先に調べる手順があり、HTML 例を別フレームワークで全面再実装する必要はない。先行5種のトークンは `:root`、御庭・型と彩はテーマクラス配下なので、追加テーマでは既存 CSS の読み込み順と適用範囲に注意する。標示盤はネイティブ入力にも効く `color-scheme` を明記している。[標示盤の適用手順](https://github.com/YanTKYS/design-skills/blob/v0.3.0/skills/l-signage-ui/SKILL.md#L26-L34)
- **今回実行した検査。** Debian GNU/Linux 13、Python 3.12.14、PyYAML 6.0.3 で `python scripts/validate-skills.py` を実行し、単独フォルダーで **7/7 通過**、README の掲載も一致した。YAML、参照、アセット、LICENSE の整合を確認する検査である。上の3件は同じ環境の headless Chromium 156.0.8078.79 と Playwright で最小の HTML を用いて確かめた。[検査の対象](../scripts/validate-skills.py)
- **今回の限界。** 適用先8件の操作を現行タグで再実行していない。新しい7アプリの独立適用も行っていない。作者の固定見本は設計の参照に限った。パターンを切り出した今回の実測はブラインド適用試験ではない。セッション開始時の Skill の自動認識・選択、実機の日本語 IME、スクリーンリーダー、OS の強制カラー、Chromium 以外のブラウザー、閉域でのアプリ全体の動作は未確認。画面・実装方式・検証版が異なるため、各エージェントの優劣を判断する材料にもならない。
- **次の開発判断。** 現行配布を継続できる。次の保守変更では、まず閉じた行とソート見出しを、幅を変えながら Tab・Enter・ポインターで再確認する。フォーカス例を更新する場合は標準テーマにも Tab を一度戻す。実用のカンバンに二色刷りを適用する機会があれば、代表操作と狭幅の実画面を記録するのが最も有益な追加検証である。今回の結果から、新デザイン、共通フレームワーク、発火条件の拡大、全件の再適用を伴う次版開発を始める必要性は低い。
