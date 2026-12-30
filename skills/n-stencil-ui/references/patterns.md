# 型と彩の最小パターン

[トークン](../assets/tokens.css) を読み込み、対象画面に `.ns-theme` を付けた例。ID は画面内で一意にする。

## 選択を元の位置で開く

~~~html
<li>
  <button type="button" aria-expanded="true" aria-controls="record-1">詳細を閉じる</button>
  <section class="ns-panel" id="record-1" aria-labelledby="record-title-1">
    <h3 class="ns-title" id="record-title-1" tabindex="-1">詳細を表示中</h3>
    <!-- 既存の詳細項目 -->
  </section>
</li>
~~~

- 既存の表を使う場合は、選択した行の直後に、全列をまたぐ詳細セルを開く。並べ替えの可否は列の専用クラスなどで管理し、`aria-sort` は現在の列だけに付ける。
- 絞り込みやページ移動で選択した記録が画面に残るかを確認してから描画する。表示と `aria-expanded` を合わせ、閉じるときはフォーカスを開閉ボタンに戻す。
- 条件・ナビを折りたたむ場合はネイティブの `details`／`summary` か、`aria-expanded` を実際の表示と更新するボタンを使う。ネイティブ部品への状態の重複指定は不要。

## 色面のあるフォーム

~~~html
<ol class="ns-steps" aria-label="手順">
  <li aria-current="step">入力（現在）</li>
  <li>確認</li>
</ol>
<section class="ns-panel ns-person" aria-labelledby="person">
  <h2 id="person">申込者</h2>
  <!-- 既存のラベルと入力欄 -->
</section>
<section class="ns-panel ns-content" aria-labelledby="content">
  <h2 id="content">参加内容</h2>
  <!-- 既存のラベルと入力欄 -->
</section>
~~~

~~~css
.ns-theme .ns-panel {
  border: 1px solid var(--ns-control);
  border-radius: var(--ns-panel);
  padding: 1rem;
}
.ns-theme .ns-title, .ns-theme .ns-steps {
  border-radius: var(--ns-cut);
  background: var(--ns-indigo);
  color: var(--ns-paper);
}
.ns-theme .ns-person { background: var(--ns-mint); }
.ns-theme .ns-content { background: var(--ns-peach); }
.ns-theme .ns-steps [aria-current="step"] {
  background: var(--ns-gold);
  color: var(--ns-ink);
  border: 2px solid currentColor;
}
:where(.ns-theme) :focus-visible { outline: 3px solid var(--ns-focus); outline-offset: 3px; }
/* 藍の面の中の操作は明るい枠。その中の黄の面では元の色に戻す。.ns-header は対象アプリの濃色の帯のクラスに合わせる */
:where(.ns-theme) :is(.ns-header, .ns-title, .ns-steps) :focus-visible { outline-color: var(--ns-paper); }
:where(.ns-theme) .ns-steps [aria-current="step"] :focus-visible { outline-color: var(--ns-focus); }
@media (forced-colors: active) {
  .ns-theme :is([aria-expanded="true"], [aria-current="step"]) { border-color: Highlight; }
}
~~~

生成りの余白で章を分け、狭い幅では DOM 順に積む。濃色面の操作には明るいフォーカス枠を使う。入力のエラーは欄の枠と具体的な文言で示し、既存の検証規則と項目への関連付けを保つ。

集計では同じ輪郭を「指標と内訳」の組に使う。区分名を両方に示し、全体と内訳で同じ区分に同じ色を割り当てる。
