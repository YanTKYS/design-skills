<p align="center">
  <img src="docs/images/readme/cover.webp" width="100%" alt="design-skills の表紙：七つの UI デザインの見本帳。糸の交点・折本・二色刷り・汀線・標示盤・御庭・型と彩の7枚の見本札が並び、それぞれの配色と模様（格子と十字、縦組みの面、網点と版ずれ、等高線、琥珀のドット文字、朱の柱と金の罫、花枝と対角を丸めた欄）を抽象化して示している">
</p>

# design-skills

設計の考え方が異なる**7つの独自の UI デザイン**を、AI エージェント（Claude Code、Codex など）に別の Web アプリへ当てはめさせるための、再利用できる Agent Skill です。見本を見てデザインを選び、その Skill のフォルダーを対象のアプリにコピーして、**デザインの名前を指定して**依頼します。

**[デザインを選ぶ](#デザインを選ぶ)**　·　**[導入する](#導入する)**　·　[最新の正式配布版](https://github.com/YanTKYS/design-skills/releases/latest)　·　[比較サイト（design-lab）](https://yantkys.github.io/design-lab/)　·　[導入ガイド](docs/guide.md)

7つとも、依頼の中で**デザインの名前を指定したときだけ**使う想定です。「ダークな UI に」「緑系の UI に」「印刷物風に」のような一般的な依頼では使いません。

## デザインを選ぶ

下の画像は、Skill を書いたときに別々の業務へ当てはめた**適用見本**の画面です。実在のシステムの画面ではありません（データはすべて架空）。業務・画面の幅・切り取り方がそれぞれ違うため、**同じ条件で並べた比較ではありません**。画像を押すと原寸で開きます。

<table>
<tr>
<td width="50%" valign="top">

<a href="docs/images/okinawa-thread-ui-preview.webp"><img src="docs/images/okinawa-thread-ui-preview.webp" width="100%" alt="糸の交点の適用見本（業務メモ）：濃藍の地に、見出しの右端の十字の模様、本文左の格子帯、章の二重罫、明るい行の指標と横棒、番号と状態から始まる一覧"></a>

### 糸の交点

宮古上布に着想した濃藍の地に、本文左の格子帯、章の二重罫、「章｜項目名｜値」の縦の軸。

<sub>**Skill**　[`okinawa-thread-ui`](skills/okinawa-thread-ui/SKILL.md)<br>**呼び方**　「糸の交点で」「okinawa-thread で」<br>**向く用途**　情報の一覧と整理、文書・メモの管理<br>**見本**　業務メモ（[検証記録](https://github.com/YanTKYS/design-lab/blob/main/examples/okinawa-thread-memo/VERIFICATION.md)）</sub>

</td>
<td width="50%" valign="top">

<a href="docs/images/h-prime-ui-preview.webp"><img src="docs/images/h-prime-ui-preview.webp" width="100%" alt="折本の適用見本（部屋の予約台帳）：生成りの地に、縦組みの団体名の面が右から左へ並び、選んだ面の葡萄色が下の予約詳細へ続く"></a>

### 折本（H′案）

生成りと葡萄色、明朝の表題。縦組みの面を右から左へ読み、フォームは右頁→左頁の見開き。狭い幅では横組みに切り替える。

<sub>**Skill**　[`h-prime-ui`](skills/h-prime-ui/SKILL.md)<br>**呼び方**　「折本で」「H′で」<br>**向く用途**　少数の一覧（1日の予約など）、2つのまとまりを並べて入力するフォーム、台帳<br>**見本**　部屋の予約台帳（[検証記録](https://github.com/YanTKYS/design-lab/blob/main/examples/h-prime-room-booking/VERIFICATION.md)）</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="docs/images/j-risograph-ui-preview.webp"><img src="docs/images/j-risograph-ui-preview.webp" width="100%" alt="二色刷りの適用見本（備品の貸出台帳）：生成りの紙に青の文字と罫、大見出しのピンクの版ずれ、右上の網点、選んだ行の網点の地と「表示中」の札、行の直下の詳細"></a>

### 二色刷り（J案）

青の版（文字・罫・操作）と蛍光ピンクの版（版ずれ・網点・影の飾りと選択の地）の二版。エラーは青の反転札と二重罫で、ピンクは使わない。

<sub>**Skill**　[`j-risograph-ui`](skills/j-risograph-ui/SKILL.md)<br>**呼び方**　「二色刷りで」「J案で」<br>**向く用途**　個性を持たせたい一覧・台帳、住民向けの案内や申込<br>**見本**　備品の貸出台帳（[検証記録](https://github.com/YanTKYS/design-lab/blob/main/examples/j-risograph-equipment-lending/VERIFICATION.md)）</sub>

</td>
<td width="50%" valign="top">

<a href="docs/images/k-shoreline-ui-preview.webp"><img src="docs/images/k-shoreline-ui-preview.webp" width="100%" alt="汀線の適用見本（照会の進捗）：表題の右に等高線の装飾、選んだ行の淡い緑の面が右の詳細の面へ続き、詳細の左端に汀線の曲線"></a>

### 汀線（K案）

淡い緑の面で関連を示し、曲線（汀線）で領域のつながりと境目を見せる。選んだ行から続く詳細、章名の陸と入力欄の水際。

<sub>**Skill**　[`k-shoreline-ui`](skills/k-shoreline-ui/SKILL.md)<br>**呼び方**　「汀線で」「K案で」<br>**向く用途**　一覧から1件を選んで詳細を読む画面、申請・照会の管理<br>**見本**　照会の進捗（[検証記録](https://github.com/YanTKYS/design-lab/blob/main/examples/k-shoreline-inquiry-tracker/VERIFICATION.md)）</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="docs/images/l-signage-ui-preview.webp"><img src="docs/images/l-signage-ui-preview.webp" width="100%" alt="標示盤の適用見本（窓口の呼び出し）：暗い盤面の区画に、呼び出し中の窓口だけが琥珀に点灯し、番号と件数をドット文字で表示、用件ごとの待ち人数を1目盛り＝1人で表示"></a>

### 標示盤（L案）

暗い盤面を区画に分け、今の状態だけを琥珀で点灯させる。件数を扱う画面では1目盛り＝1件の点灯。件数などを 5×7 のドット文字で点灯させてもよい（任意の装飾。数値は普通の文字で読める。時計のように数値そのものを読ませる表示では使わなくてよい）。

<sub>**Skill**　[`l-signage-ui`](skills/l-signage-ui/SKILL.md)<br>**呼び方**　「標示盤で」「L案で」<br>**向く用途**　状態の表示、進捗・窓口の管理、手順のある入力<br>**見本**　窓口の呼び出し（[検証記録](https://github.com/YanTKYS/design-lab/blob/main/examples/l-signage-counter-queue/VERIFICATION.md)）</sub>

</td>
<td width="50%" valign="top">

<a href="docs/images/m-courtyard-ui-preview.webp"><img src="docs/images/m-courtyard-ui-preview.webp" width="100%" alt="御庭の適用見本（公用車点検台帳）：朱の柱と金の細罫で囲った詳細の中央に車両名、左右に管理番号と次回点検期限"></a>

### 御庭（M案）

生成りの作業面を朱の柱と金の細罫で囲い、中央の主題を左右の参照情報で支える。狭い幅では主題から縦に読む。

<sub>**Skill**　[`m-courtyard-ui`](skills/m-courtyard-ui/SKILL.md)<br>**呼び方**　「御庭で」「M案で」<br>**向く用途**　主題と番号・期限などを照合する台帳、複数の章がある入力画面<br>**見本**　公用車点検台帳（[検証記録](https://github.com/YanTKYS/design-lab/blob/592481b3987f016b811e83d0a1bdc5fb48ed5bce/examples/m-courtyard-fleet-inspection/VERIFICATION.md)）</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="docs/images/n-stencil-ui-preview.webp"><img src="docs/images/n-stencil-ui-preview.webp" width="100%" alt="型と彩の適用見本（市民講座の申込）：藍の手順欄では現在地が黄、申込者と講座の欄は淡緑と淡橙で対角の二隅が丸い"></a>

### 型と彩（N案）

藍・黄・生成りを軸に、意味のあるまとまりに対角二隅を丸めた輪郭を使う。記録を選ぶと元の位置で詳細が開く。

<sub>**Skill**　[`n-stencil-ui`](skills/n-stencil-ui/SKILL.md)<br>**呼び方**　「型と彩で」「N案で」<br>**向く用途**　参加者と講座を入力する申込、一覧から一件を開いて読む画面<br>**見本**　市民講座の申込（[検証記録](https://github.com/YanTKYS/design-lab/blob/592481b3987f016b811e83d0a1bdc5fb48ed5bce/examples/n-stencil-workshop-registration/VERIFICATION.md)）</sub>

</td>
<td width="50%" valign="top">

### 同じ画面で見比べる

7つのデザインの元になった申請管理の画面（一覧・フォーム・ダッシュボード）は、design-lab の[比較サイト](https://yantkys.github.io/design-lab/)で、ほかの公開デザインシステムと並べて見比べられます。

迷ったときは、対象の画面が「一覧から1件を読む」「入力の手順を進める」「状態を一目で示す」のどれに近いかで、上の「向く用途」から選ぶのが近道です。

<sub>各 Skill の詳しい規則は、リンク先の `SKILL.md` と `references/` にあります。</sub>

</td>
</tr>
</table>

## 導入する

Skill は**使うアプリのリポジトリ（またはユーザーの設定フォルダー）にコピーしたときだけ**読み込まれます。このリポジトリが GitHub にあるだけでは、エージェントがほかのリポジトリの作業で自動的に使うことはありません。

1. **Skill のフォルダーを丸ごとコピーする。** `skills/<Skill 名>/` を、`references/`・`assets/`・`LICENSE` を含めてフォルダーごとコピーします。`SKILL.md` だけでは足りません。

   | エージェント | 対象のリポジトリだけで使う | 自分の全リポジトリで使う |
   | --- | --- | --- |
   | Claude Code | `<アプリのリポジトリ>/.claude/skills/<Skill 名>/` | `~/.claude/skills/<Skill 名>/` |
   | Codex | `<アプリのリポジトリ>/.agents/skills/<Skill 名>/` | `~/.agents/skills/<Skill 名>/` |

   Bash の例（アプリのリポジトリの直下で。`src=` の1行だけ、clone した場所と使う Skill 名に変える。Codex はコピー先を `.agents/skills` に）：

   ```bash
   src="$HOME/projects/design-skills/skills/h-prime-ui"
   mkdir -p .claude/skills
   cp -R "$src" .claude/skills/
   ```

   PowerShell の例、フォルダーが二重になるのを避ける指定、コピー後の構成と各 Skill の `assets/` は、[導入ガイド](docs/guide.md#コマンドでコピーする)にあります。

2. **デザインの名前を明示して依頼する。** 変えてはいけない動作と、確かめてほしい幅や状態も添えます。

   ```text
   この画面（src/pages/memo.html）を「糸の交点」の見た目に改修してください。
   保存・検証の処理は変えないでください。375px と 1280px で崩れないか確認してください。
   ```

   ```text
   窓口の呼び出し画面（src/counter/）を「標示盤」（L案）の見た目にしてください。
   呼び出し・保存・権限は変えないでください。琥珀は呼び出し中の窓口と選んだ状態だけにし、
   ドット文字の件数と読み上げる文字の件数が同じか、強制カラーでも選択が分かるか確認してください。
   ```

既存のアプリでは、依頼がない限り**現行のデザインを標準のまま残し**、Skill を選べる追加のテーマとして試します。依頼していないテーマの切替機能は、エージェントに勝手に作らせません。進め方の全体（検証用ブランチでの置き換え、テーマの切替を頼むときの条件、MIT の表示の残し方、使わなかった部品の報告）と、ほかの依頼の例は[導入ガイド](docs/guide.md#既存のアプリに試すとき)にあります。

### Skill を更新するとき

同じ手順でコピー先の同じフォルダーへ上書きします。上書きの前に、コピー先で独自に変えたファイル（`tokens.css` の値、`SKILL.md` の追記など）があれば退避します。上書きでは新しい版でなくなったファイルが残るため、残したくない場合に限り、独自の変更を退避したうえでコピー先の Skill 名のフォルダーを削除してからコピーします。詳しくは[導入ガイド](docs/guide.md#skill-を更新するとき)へ。

### 版（バージョン）

配布版は、リポジトリ全体で1つの版番号とタグ（`vX.Y.Z` の形）で示し、各 `SKILL.md` の `metadata.version` と一致します。決まった版は、[Releases](https://github.com/YanTKYS/design-skills/releases) に添付の `design-skills-vX.Y.Z.zip`（7つの Skill のフォルダーだけをまとめたもの。`v0.3.2` から）で入手するか、タグを指定して clone します。版の扱いの詳細は[導入ガイド](docs/guide.md#版バージョン)、版ごとの変更は [CHANGELOG.md](CHANGELOG.md) にあります。

```bash
# vX.Y.Z は、Releases にある使う版のタグに置き換える
git clone --branch vX.Y.Z https://github.com/YanTKYS/design-skills.git
```

## このリポジトリと design-lab の役割

| リポジトリ | 役割 |
| --- | --- |
| **design-skills**（ここ） | 配布する Skill の**正本**。Skill の更新はここで行う |
| [design-lab](https://github.com/YanTKYS/design-lab) | 15デザインの調査・比較サイト（[公開ページ](https://yantkys.github.io/design-lab/)）と、Skill を作ったときの固定の適用見本・検証記録の正本 |

Skill の元になったデザインと、Skill を作ったときの見本は design-lab にあります。御庭・型と彩の文化的な着想と構成は、同リポジトリの[設計資料](https://github.com/YanTKYS/design-lab/blob/77efd98d3af761dba7cfb9291c3788c0c2e6cab4/docs/shuri-bingata/three-screens/README.md)で読めます。形式は [Agent Skills の仕様](https://agentskills.io/specification)（`SKILL.md` と任意の `references/`・`assets/`）に合わせています。

## 検証の状況

- **形式の検査**：[scripts/validate-skills.py](scripts/validate-skills.py) を、プルリクエストと `main` への push のたびに GitHub Actions で実行しています。frontmatter、参照ファイル・アセットの実在、`LICENSE` の一致、この README の「デザインを選ぶ」と `skills/` の対応を確かめます。
- **独立したセッションでの適用（7種類・計8件）**：Skill を作ったのとは別のセッションで、Skill を明示して別のアプリに適用し、PR はすべてマージ済みです。検証した版は `0.1`〜`0.3.0-dev` で、Skill ごとに異なります。
- **Skill を書いた本人による適用見本（7つ）**：上の画像の見本です。作り手が原本を知っているため、独立した適用の評価ではありません。
- **まだ確かめていないこと**：表に挙げた以外の画面・エージェントでの再現性（独立適用は各 Skill につき1〜2件。二色刷りは試験用ファイル1つ）、Claude Code・Codex での Skill の自動認識と選択、スクリーンリーダー・実機の IME・Chromium 以外のブラウザー・実際の OS の強制カラーなどの実機での確認。

適用先の PR・エージェント・検証した版の一覧と、各見本の検証記録は [docs/verification.md](docs/verification.md) にあります。

## 変更を提案する

- `SKILL.md`・`references/`・`assets/` など **Skill 本体の修正は、このリポジトリ（design-skills）** に Issue またはプルリクエストで送ってください。比較サイトと、Skill を作ったときの固定の見本・検証記録は [design-lab](https://github.com/YanTKYS/design-lab) にあります。
- プルリクエストの前に、少なくとも次を実行して通ることを確かめてください（Python 3）：`pip install -r scripts/requirements.txt` のあと `python scripts/validate-skills.py`。
- 見た目や操作の不具合を報告するときは、Skill 名・画面の幅・再現の手順（できればブラウザー名も）を添えてください。

## 注意

- 7つはいずれも design-lab で作った**独自のデザイン**（名称は仮称）です。公式のデザインシステム、伝統工芸・実在の印刷物・地図・表示器の再現ではありません。
- Skill に入っているのは、色・書体・罫のトークンと規則、最小の例、小さな自作の素材だけです。design-lab の比較サイトの CSS・HTML・JavaScript は含まず、対象アプリの仕組みに合わせて書く前提です。
- 模様・等高線・ドット文字の字形・瓦・花枝は、第三者の素材を含まない自作のものです。
- README の見本の画像（`docs/images/<Skill 名>-preview.webp`）は、design-lab の適用見本の画面写真を切り取って縮小したものです。
- 表紙（`docs/images/readme/cover.webp`）は、各 Skill の `assets/` にある自作の素材とトークンの色だけで組んだ図案で、実装された画面ではありません。元データは [cover-source.html](docs/images/readme/cover-source.html) です（書き出しに使った書体は Noto Serif JP・Noto Sans JP・IBM Plex Mono。いずれも SIL Open Font License 1.1）。

## ライセンス

- このリポジトリのファイル（7つの Skill、その中の自作のアセット、README などの文書と画像、検査用のスクリプト）は [MIT License](LICENSE) です。
- 商用での利用、改変、複製、再配布、販売（改変したものを含む）ができます。その際は、著作権表示と許諾文（`LICENSE` の全文）を残してください。無保証です。
- 各 Skill のフォルダーにも同じ `LICENSE` を入れてあります。上の「導入する」のとおりフォルダーごとコピーすれば、許諾文も一緒に入ります。`SKILL.md` の frontmatter にも `license: MIT` と書いてあります。Skill を取り込んでも、対象のアプリ全体のライセンスを変える必要はありません。
- 元の Skill（正本）は [YanTKYS/design-skills](https://github.com/YanTKYS/design-skills) です。更新はここで行います。
- この許諾は、このリポジトリのファイルだけに及びます。[design-lab](https://github.com/YanTKYS/design-lab) の比較サイト・見本、比較サイトで並べている公開デザインシステムの素材には及びません（それぞれの許諾条件に従います）。

リポジトリの説明文・Topics・共有用の画像（Social preview）の設定方法は [docs/repository-settings.md](docs/repository-settings.md) にあります（リポジトリの管理者向け）。正式リリースの手順も同じ文書にあります。
