# 御庭の最小パターン

[トークン](../assets/tokens.css) を読み込み、対象画面のルートを `.mc-theme` とした例。開閉・検証・保存の処理は対象アプリのものを使う。

## 台帳と選択した一件

~~~html
<button type="button" aria-expanded="true" aria-controls="record-1">詳細を閉じる</button>
<section class="mc-record" id="record-1" aria-labelledby="subject-1">
  <h2 id="subject-1" tabindex="-1">対象の名称</h2>
  <dl class="mc-reference mc-id"><dt>管理番号</dt><dd>A-14</dd></dl>
  <dl class="mc-reference mc-due"><dt>次の期限</dt><dd><time datetime="2026-12-18">12月18日</time></dd></dl>
</section>
~~~

~~~css
.mc-theme .mc-record {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 2fr) minmax(0, 1fr);
  grid-template-areas: "id subject due";
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: var(--mc-sheet);
  color: var(--mc-ink);
  border-inline: 6px solid var(--mc-red);
  border-block-start: 4px double var(--mc-brass);
}
.mc-theme .mc-record[hidden] { display: none; }
.mc-theme .mc-record h2 { grid-area: subject; overflow-wrap: anywhere; }
.mc-theme .mc-reference { margin: 0; padding: .75rem; background: var(--mc-stone); }
.mc-theme .mc-reference dd { margin-inline-start: 0; overflow-wrap: anywhere; }
.mc-theme .mc-id { grid-area: id; }
.mc-theme .mc-due { grid-area: due; }
@media (max-width: 740px) {
  .mc-theme .mc-record { grid-template-columns: 1fr; grid-template-areas: "subject" "id" "due"; }
}
@media (forced-colors: active) {
  .mc-theme [aria-expanded="true"] { border: 2px solid Highlight; }
}
~~~

台帳が表なら、詳細は選択行の直後の `tr` 内で全列にまたがるセルへ置ける。一覧を再描画する場合、開いた対象とフォーカスをキーで管理する。閉じるときは `hidden` と `aria-expanded` を同時に更新する。

## ヘッダー、フォーム、集計

~~~css
:where(.mc-theme) :focus-visible { outline: 3px solid var(--mc-focus); outline-offset: 3px; }
/* 濃色の帯の中の操作。.mc-header は対象アプリの帯のクラスに合わせる */
:where(.mc-theme) .mc-header :focus-visible { outline-color: var(--mc-on-dark); }
~~~

- 濃色の帯では文字とボタンの文字を `--mc-on-dark` にし、ボタンのホバー面には `--mc-header-hover` を使う。フォーカスには明るい外枠を付け、生成りの作業面では `--mc-focus` の外枠にする。
- 複数の章を持つ入力なら、各 `section` に見出しを付け、`grid-template-columns: minmax(8rem, 1fr) minmax(0, 3fr)` で章名と入力欄をそろえる。狭幅では1列にする。エラーは欄の文言と太枠、`aria-describedby` で示す。入力→確認の主ボタンが1つなら中央に置き、戻る・取消などの操作とは順序を区別する。
- 集計で主指標と2つの関連値が既にあるなら、上の主題→参照値の順で書き、軸を共有する。値・単位・期間を文字で示す。狭幅では主指標から一列に読む。
