# AGENTS.md

AI エージェントがこのリポジトリを変更するときの固有ルールです。仕様の詳細は [README.md](README.md)・[docs/guide.md](docs/guide.md)・各 `skills/<名前>/SKILL.md` が正本で、ここには重ねて書きません。

## 前提

- ここは配布する Agent Skill（`skills/` の7つ）の**正本**。比較サイトと、Skill を作ったときの固定の見本・検証記録は [design-lab](https://github.com/YanTKYS/design-lab) にあり、役割を混ぜない。
- 依頼された Skill 以外のフォルダー、`LICENSE`、他の Skill の記述を無断で変えない。Issue の範囲外の再設計や規則の追加をしない。
- 7つは独自のデザイン（名称は仮称）。公式のデザインシステムや実在の様式の再現と書かない。第三者の素材を入れない。

## Skill の編集

- Skill のフォルダーは、丸ごとコピーするだけで動く自己完結にする。フォルダーの外のファイル（`docs/`・`scripts/` など）を参照しない。`AGENTS.md`・`scripts/`・`.github/` は配備対象に含めない。
- `description` は、デザインの名前を指定された依頼だけで使う書き方を保つ（一般的な「ダークな UI に」などで反応させない）。
- 各 Skill の `LICENSE` はリポジトリ直下の `LICENSE` と同一にし、`SKILL.md` の `license: MIT` を保つ。
- README の「デザインを選ぶ」と `skills/` のフォルダーを過不足なく一致させる。Skill を追加・改名したら両方を直す。

## 版と変更履歴

- 版番号はリポジトリ全体で1つ。タグ・各 `SKILL.md` の `metadata.version`・README と guide の版の記述を一致させる。依頼がない限り版を上げない。リリースの作成とタグ付けは依頼があるときだけ。
- 利用者に関係する変更は、[CHANGELOG.md](CHANGELOG.md) の `[Unreleased]` に既存の書式で追記する。

## 検証

- 変更後に `pip install -r scripts/requirements.txt && python scripts/validate-skills.py` を実行し、通ることを確かめる。
- 実際に行っていない確認（実機・スクリーンリーダー・他のブラウザー・独立した適用など）を、行ったとも「確認済み」とも書かない。[docs/verification.md](docs/verification.md) と README の「検証の状況」に、実施していない実績や件数を足さない。未確認の点は PR に明記する。

## PR

- PR を作成し、マージはレビュー後に人が行う。エージェントはマージしない。
