# 導入ガイド

[README に戻る](../README.md)

Skill を対象のアプリに入れる手順、更新、既存のアプリへの適用、版の扱いをまとめます。README の「[導入する](../README.md#導入する)」の詳しい版です。

Skill は**使うアプリのリポジトリ（またはユーザーの設定フォルダー）にコピーしたときだけ**読み込まれます。このリポジトリが GitHub にあるだけでは、エージェントがほかのリポジトリの作業で自動的に使うことはありません。また、7つとも依頼の中で**デザインの名前を指定したときだけ**使う想定です。「ダークな UI に」「緑系の UI に」「印刷物風に」のような一般的な依頼では使いません。

## 配置先

使う Skill のフォルダーを、`references/`・`assets/`・`LICENSE` を含めて**丸ごと**コピーします（シンボリックリンクは不要です。Windows でもエクスプローラーでのコピーで足ります）。

| エージェント | 対象のリポジトリだけで使う | 自分の全リポジトリで使う |
| --- | --- | --- |
| Claude Code | `<アプリのリポジトリ>/.claude/skills/<Skill 名>/` | `~/.claude/skills/<Skill 名>/` |
| Codex | `<アプリのリポジトリ>/.agents/skills/<Skill 名>/` | `~/.agents/skills/<Skill 名>/` |

## コマンドでコピーする

### Bash

アプリのリポジトリの直下で実行します。書き換えるのは `src=` の1行だけです。`$HOME/projects/design-skills` は仮の置き場所なので、このリポジトリを clone した場所に、`h-prime-ui` は使う Skill 名に変えます。引用符で囲んであるので、パスに空白があってもそのまま動きます。

Claude Code の場合：

```bash
# この1行だけ、実際に clone した場所と使う Skill 名に変える
src="$HOME/projects/design-skills/skills/h-prime-ui"
mkdir -p .claude/skills
cp -R "$src" .claude/skills/
```

Codex の場合（コピー先だけが違う）：

```bash
# この1行だけ、実際に clone した場所と使う Skill 名に変える
src="$HOME/projects/design-skills/skills/h-prime-ui"
mkdir -p .agents/skills
cp -R "$src" .agents/skills/
```

### PowerShell（Windows）

アプリのリポジトリの直下で実行します。`$src` はこのリポジトリの Skill のフォルダー、`$dest` はコピー先の `skills` フォルダーです。パスに空白があっても、引用符で囲めばそのまま使えます。

```powershell
$src  = "$env:USERPROFILE\Documents\design skills\skills\h-prime-ui"   # このリポジトリを置いた場所に合わせる
$dest = ".claude\skills"                                                # Codex は ".agents\skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Path $src -Destination $dest -Recurse -Force
```

- `-Destination` には Skill 名のフォルダーではなく、その親の `skills` フォルダーを指定します。`.claude\skills\h-prime-ui` を直接指定すると、そのフォルダーが既にあるときに `h-prime-ui\h-prime-ui` と二重になります。
- 自分の全リポジトリで使う場合は、`$dest` を `"$env:USERPROFILE\.claude\skills"`（Codex は `"$env:USERPROFILE\.agents\skills"`）にします。
- 更新するときの扱いは、下の「[Skill を更新するとき](#skill-を更新するとき)」を見てください。

## コピー後の構成

```text
.claude/skills/h-prime-ui/     （Codex は .agents/skills/h-prime-ui/）
├── SKILL.md
├── LICENSE                    （MIT License。消さずに残す）
├── references/
│   ├── design-principles.md
│   └── patterns.md
└── assets/
    └── tokens.css
```

各 Skill の `assets/` に入っているもの：

| Skill | assets |
| --- | --- |
| okinawa-thread-ui | `tokens.css`、`thread-pattern.svg`（見出しの模様） |
| h-prime-ui | `tokens.css` |
| j-risograph-ui | `tokens.css` |
| k-shoreline-ui | `tokens.css`、`k-shore.svg`（表題の等高線） |
| l-signage-ui | `tokens.css`、`dot-digits.js`（5×7 のドット文字を描く小さな関数） |
| m-courtyard-ui | `tokens.css`、`courtyard.svg`（瓦に着想した任意の装飾） |
| n-stencil-ui | `tokens.css`、`flower.svg`（任意の花枝の装飾） |

## Skill を更新するとき

- 基本は、上と同じコマンドでコピー先の同じフォルダーへ**上書き**します。
- 上書きの前に、コピー先で独自に変えたファイル（`tokens.css` の値、`SKILL.md` の追記など）がないかを確かめ、あれば退避しておきます。コピーした側で値を変えた場合は、どちらを正とするかを対象リポジトリの設計メモなどに書いておきます。
- 上書きでは、新しい版でなくなったファイルがコピー先に残ります。古いファイルを残したくない場合に限り、独自の変更を退避したうえで、コピー先の Skill 名のフォルダー（例：`.claude/skills/h-prime-ui`、PowerShell では `.claude\skills\h-prime-ui`）を削除してからコピーします。

## 既存のアプリに試すとき

既存のアプリに適用するときの進め方です（各 `SKILL.md` の手順にも短く書いてあります）。

- 依頼がない限り、**現行のデザインを標準のまま残し**、Skill を選べる追加のテーマとして試します（明示的に置き換えを頼む場合や、新しいアプリは別）。依頼していないテーマの切替機能は、エージェントに勝手に作らせません。
- 頼む範囲（画面・共通部品・ダイアログ）を書いておくと、適用漏れに気づきやすくなります。エージェントには、範囲に含まれるダイアログや、空・読み込み中・エラーなどの状態も作業の前に洗い出し、適用しないものは理由を報告するよう伝えます。範囲の外まで置き換える必要はありません。
- 独立適用の検証を明示的に頼んだ場合は、検証用ブランチでデザインを置き換え、PR で現行画面と比較できます。正式採用はレビュー後に判断します。比較のために切替 UI や画面の恒久的な複製を作る必要はありません。
- テーマの切替を頼む場合は、標準を初期値にし、選んだテーマの保存、既存の明暗の配色モード、データ・主要操作・URL を保ち、テーマの CSS の範囲を分けるよう伝えます。
- Skill のコードや素材を取り込んだら、MIT の著作権表示と許諾文の全文を、アプリの配布物にも残します（1つの HTML ならコメント、静的サイトなら配布するファイルなど）。アプリ全体のライセンスは変えません。
- Skill の部品をすべて入れることより、アプリの目的・読みやすさ・操作のしやすさを優先します。既存の機能にない部品は足さず、使わなかった部品とその理由を報告してもらいます。

## 依頼の例

README に載せた2つ（糸の交点・標示盤）のほかの例です。どれも、デザインの名前と、変えてはいけない動作、確かめてほしい点を書いています。

```text
車両台帳の詳細を「御庭」（M案）で整えてください。車両名を中心に、既存の管理番号と点検期限を両脇に置き、
狭い幅では車両名から読めるようにしてください。検索と選択の動作は保ってください。
```

```text
講座の申込フォームを「型と彩」（N案）で整えてください。申込者と参加内容を章ごとにまとめ、
既存の入力検証と確認画面への遷移を保ってください。
```

## 版（バージョン）

- 配布版は、リポジトリ全体で1つの版番号とタグ（例：`v0.3.2`）で示します。各 `SKILL.md` の `metadata.version`（例：`"0.3.2"`）は、そのタグの版と同じです。フォルダーだけをコピーした後も、コピー先の `SKILL.md` で、どの版から取ったかが分かります。
- 配布タグ以外からコピーする場合は、元のコミットも控えてください。
- 決まった版は、次のどれかで取ります。どれも Skill の中身は同じで、使う Skill のフォルダーを[配置先](#配置先)へコピーします。

| 入手のしかた | 中身 |
| --- | --- |
| [Releases](https://github.com/YanTKYS/design-skills/releases) の `design-skills-vX.Y.Z.zip`（`v0.3.2` から） | `skills/` の全 Skill のフォルダーだけ（`references/`・`assets/`・`LICENSE` を含む）。Skill を使うだけならこれで足ります |
| Releases の「Source code」（GitHub が自動で付ける） | README・`docs/`・検査用のスクリプトなどを含むリポジトリ全体 |
| タグを指定した clone（下の例） | リポジトリ全体と Git の履歴。上の[コマンドでコピーする](#コマンドでコピーする)の例はこの形が前提で、ZIP を使うときは `src` を展開先の `skills/<Skill 名>` に変えます |

```bash
# vX.Y.Z は、Releases にある使う版のタグに置き換える
git clone --branch vX.Y.Z https://github.com/YanTKYS/design-skills.git
```

- 版番号は、取った配布版の目安です。コピー先で変えた内容が配布版と同じであることや、新しい版が出たことの通知までは保証しません。
- 版ごとの変更は [CHANGELOG.md](../CHANGELOG.md) にまとめます。README・この文書・各 Skill の文書は今の使い方と仕様だけを書き、変更の経緯は CHANGELOG、詳しい議論と確認の記録は Issue・プルリクエストに残します。
