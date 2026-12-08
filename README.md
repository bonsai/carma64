# carma64

ヨガとカーマ・スートラの **8 × 8 = 64** の世界観。PC WEB向け。

## 世界観

- **ヨガ**：八支則（アシュタンガ）を縦軸に置く。生き方・身体・呼吸・感覚・集中・瞑想へと深まる8つの階梯。
- **カーマ・スートラ**：64の技芸（カラー）を横軸に置く。愛と生活を豊かにする技芸の総体。
- 両者を **8×8＝64の格子** で重ねる。64の升目ひとつひとつが、ヨガの階梯と技芸の分類が交わる場所になる。
- 禁欲と快楽を対立させず、同じ格子の行と列として読むための地図。

## 形

- `public/index.html` — PC WEB版グリッド（1画面、升目クリックで詳細）
- `public/grid.svg` — 曼荼羅風グリッド図
- `public/grid.json` — 正本データ（行・列・64升目とメタデータ）
- `build_grid.py` — json / svg / html を生成する

列の8分類（音楽・歌／舞踊・身体／文学・言語／造形・装飾／料理・香り／遊戯・社交／生活・家政／愛・身体知）は、64技芸を8つずつ束ねるための**仮置き**であり、伝統的な分類そのものではない。

## ローカル確認

```sh
python3 build_grid.py
python3 -m http.server 8000 --directory public
# http://127.0.0.1:8000 を開く
```

## Cloudflare Pages デプロイ手順（TOY側）

公開デプロイ自体は、TOY側で wrangler ログイン後に行う。

```sh
npx wrangler login
npx wrangler pages deploy public --project-name carma64
```

`wrangler.toml` に `pages_build_output_dir = "public"` を設定済み。

## 次に決めること

- 64技芸の正式な列挙と、8分類への束ね方
- 64升目それぞれの名前・一文
- 格子の読み方（行優先／列優先／対角線）
