# 検証の記録

[README に戻る](../README.md)

README の「[検証の状況](../README.md#検証の状況)」の詳しい版です。何を確かめ、何をまだ確かめていないかを、Skill の版と範囲を添えて書きます。

## 確かめたこと

### Agent Skills の形式

[scripts/validate-skills.py](../scripts/validate-skills.py) を、プルリクエストと `main` への push のたびに GitHub Actions で実行しています。

- `skills/` にある Skill をフォルダーごと一時フォルダーへ1つずつコピーし、`SKILL.md` の frontmatter が実際の YAML パーサー（PyYAML）で読めること。
- `name` とフォルダー名の一致・`name` の文字種・`description` の長さなどの仕様上の制約。
- `references/`・`assets/` への相対リンクと本文で挙げたアセットが、Skill のフォルダーの中に実在すること。
- フォルダーの中の `LICENSE` がリポジトリ直下の `LICENSE` と同じ内容で、frontmatter の `license` が `MIT` であること。
- README の「デザインを選ぶ」に載せた Skill と `skills/` のフォルダーが過不足なく一致すること（フォルダーだけ追加して掲載を忘れた場合、掲載したままフォルダーを消した場合はエラー）。

手元では `pip install -r scripts/requirements.txt` のあと `python scripts/validate-skills.py` で同じ検査ができます（`scripts/` と `.github/` は検査用で、Skill のフォルダーにはコピーしません）。外部リンクの到達、エージェントによる自動選択、見た目は検査しません。

### 独立したセッションでの適用（7種類・計8件）

各 Skill を作成したセッションとは別のセッションで、対象の Skill を明示して適用しました。下表の PR はすべてマージ済みです。検証した版はそれぞれ異なり、現行の `v0.3.1` を8件に再適用した実績ではありません。

| Skill | 適用先 | エージェント | 検証した Skill の版 | 適用の形 |
| --- | --- | --- | --- | --- |
| okinawa-thread-ui | [markdown-library PR #11](https://github.com/YanTKYS/markdown-library/pull/11)、[okinawa-watch PR #12](https://github.com/YanTKYS/okinawa-watch/pull/12) | Codex | `0.1`（design-lab 版） | 文書ライブラリとニュース一覧の外観に適用 |
| j-risograph-ui | [kanban PR #18](https://github.com/YanTKYS/kanban/pull/18) | Mistral Vibe Code | `0.1`（当時の main） | 試験用の `iKanbanPilot.html` にテーマを追加 |
| h-prime-ui | [since PR #9](https://github.com/YanTKYS/since/pull/9) | Mistral Vibe Code | `0.1.0` | 標準のテーマを残し、選べるテーマを追加 |
| k-shoreline-ui | [devlog PR #32](https://github.com/YanTKYS/devlog/pull/32) | Mistral Vibe Code | `0.1.0` | 標準のテーマを残し、選べるテーマを追加 |
| l-signage-ui | [clock PR #35](https://github.com/YanTKYS/clock/pull/35) | Mistral Vibe Code | `0.1.0` | 標準のテーマを残し、選べるテーマを追加 |
| m-courtyard-ui | [okinawa-dx-report PR #5](https://github.com/YanTKYS/okinawa-dx-report/pull/5) | Claude Code | `0.3.0-dev` | 同梱 Skill を参照し、検証用ブランチで調査レポートのデザインを置換 |
| n-stencil-ui | [proxypac PR #11](https://github.com/YanTKYS/proxypac/pull/11) | Claude Code | `0.3.0-dev` | 同梱 Skill を参照し、検証用ブランチで設定・テスト画面のデザインを置換 |

御庭・型と彩の合格は、指針補足前の [`81b96d1`](https://github.com/YanTKYS/design-skills/commit/81b96d10a81c757ddef49870909092174295ec87) を対象に、各 PR の Chromium での操作確認の報告と、差分・保存画像のレビューに基づいています。

### Skill を書いた本人による適用見本（7つ）

Skill を書いた同じ作業の中で、比較サイトにない別の業務に当てはめた見本です。README の画像はこの見本の画面写真です。作り手が原本の実装を知っているため、**独立した適用の評価ではありません**。見本と検証記録は design-lab にあります。

| Skill | 見本（design-lab） | 検証記録 |
| --- | --- | --- |
| okinawa-thread-ui | 業務メモ | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/main/examples/okinawa-thread-memo/VERIFICATION.md) |
| h-prime-ui | 部屋の予約台帳 | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/main/examples/h-prime-room-booking/VERIFICATION.md) |
| j-risograph-ui | 備品の貸出台帳 | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/main/examples/j-risograph-equipment-lending/VERIFICATION.md) |
| k-shoreline-ui | 照会の進捗 | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/main/examples/k-shoreline-inquiry-tracker/VERIFICATION.md) |
| l-signage-ui | 窓口の呼び出し | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/main/examples/l-signage-counter-queue/VERIFICATION.md) |
| m-courtyard-ui | 公用車点検台帳 | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/592481b3987f016b811e83d0a1bdc5fb48ed5bce/examples/m-courtyard-fleet-inspection/VERIFICATION.md) |
| n-stencil-ui | 市民講座の申込 | [VERIFICATION.md](https://github.com/YanTKYS/design-lab/blob/592481b3987f016b811e83d0a1bdc5fb48ed5bce/examples/n-stencil-workshop-registration/VERIFICATION.md) |

## まだ確かめていないこと

- 独立適用は各 Skill につき1〜2件です。表に挙げた画面・エージェント以外での再現性は未確認です。二色刷りの検証範囲は試験用ファイル1つです。
- Claude Code・Codex で、セッションの開始時に Skill が自動で認識され、依頼に応じて選ばれること。
- スクリーンリーダー、実機の IME、Chromium 以外のブラウザ、実際の OS の強制カラーなど、実機での確認。

`v0.3.0` の時点で行った保守の評価は [evaluation-v0.3.0.md](evaluation-v0.3.0.md) にあります。
