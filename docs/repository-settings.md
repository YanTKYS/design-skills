# リポジトリの表示の設定と正式リリース（管理者向け）

[README に戻る](../README.md)

GitHub のリポジトリの説明文・Topics・共有用の画像（Social preview）は、リポジトリの設定です。ファイルをマージしただけでは反映されません。リポジトリの管理者が GitHub の画面で設定します。

## 説明文（Description）

リポジトリのトップページの右側「About」の歯車から入力します。

```text
Reusable Agent Skills for applying seven original UI designs to web apps (Claude Code / Codex).
```

## Topics

同じ「About」の画面の「Topics」に入力します（小文字・ハイフン区切り）。

```text
agent-skills
ui-design
design-system
claude-code
codex
web-ui
```

## 共有用の画像（Social preview）

「Settings」→「General」→「Social preview」の「Edit」→「Upload an image…」で、[images/social-preview.png](images/social-preview.png)（1280×640px）を選びます。リンクを共有したときのカード（SNS・チャットなど）に表示されます。

![共有用の画像：design-skills の題名と、糸の交点・折本・二色刷り・汀線・標示盤・御庭・型と彩の7つの適用見本の画面を並べたもの](images/social-preview.png)

画像の7つの画面は、README のプレビュー画像（`docs/images/<Skill 名>-preview.webp`）と同じ適用見本から作りました。

## 正式リリース

タグと Release は、GitHub Actions の「Release skills」（[release.yml](../.github/workflows/release.yml)）を手動で実行して作ります。push やマージだけでは公開されません。版番号は各 `SKILL.md` の `metadata.version` から取るので、実行時の入力はありません。

1. リリースの準備を `main` にマージしておきます。全 Skill の `metadata.version` をそろえ、[CHANGELOG.md](../CHANGELOG.md) に `## [X.Y.Z] - YYYY-MM-DD` の節と比較リンクを書きます。この節がそのまま Release の本文になるので、日付が公開日と違う場合は、実行の前に直します。
2. **Actions → Release skills → Run workflow** で **main** を選んで実行します。main 以外を選ぶと、何もせずに終わります（ジョブは skipped）。
3. 実行が終わったら、[Releases](https://github.com/YanTKYS/design-skills/releases) の本文と添付の `design-skills-vX.Y.Z.zip`、[Tags](https://github.com/YanTKYS/design-skills/tags) のコミットを確かめます。README は最新の Release を指すので、公開後の書き換えは要りません。

Workflow は、Skill の検査 → 版と変更履歴の検査・ZIP の作成 → 同じ版のタグと Release（ドラフトを含む）がないことの確認 → ドラフトの作成と ZIP の添付・照合 → タグの作成と公開、の順に進みます。

### 途中で失敗したとき

Actions で失敗したステップのログを見ます。既にあるタグや Release を、Workflow が上書き・削除することはありません。

| 失敗したところ | 残るもの | 対応 |
| --- | --- | --- |
| `prepare`（検査・ZIP の作成） | なし | 原因を直して `main` にマージし、もう一度実行する |
| 既存のタグ・Release の確認 | 前からあるタグ・Release | 公開済みの版なら、版番号を上げる。前回の失敗で残ったドラフトなら、下の行と同じ |
| ドラフトの作成・ZIP の添付 | ドラフトの Release が残ることがある（タグはない） | Releases でドラフトの中身を確かめ、削除してからもう一度実行する |
| タグの作成・公開 | ドラフト。タグもできていることがある | Tags のコミットが実行したコミットと同じかを確かめる。同じで、ドラフトに ZIP が付いていれば、ドラフトを画面から公開する。違う場合は公開せず、タグができた経緯を調べる |

### 手元で確かめる（公開しない）

変更をコミットした状態で実行します。ZIP は `HEAD` から作り、検査したファイルと照合します。

```bash
pip install -r scripts/requirements.txt
python scripts/validate-skills.py && python scripts/prepare-release.py /tmp/design-skills-release
unzip -l /tmp/design-skills-release/design-skills-v*.zip
cat /tmp/design-skills-release/notes.md
```
