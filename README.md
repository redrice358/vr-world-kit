# VR World Kit

Quest のブラウザで歩き回れる VR 空間を、`layout.json` に「何を・どこに・どんな大きさと色で」置くかを書くだけで作れるテンプレートです。最初は箱や円柱の仮モデルで組み、あとから Blender で作ったモデルに 1 つずつ差し替えていけます。

## ファイル構成

```
index.html                 本体（Three.js + WebXR、1ファイル）
layout.json                空間の定義（サンプル「苔の中庭」）
models/                    Blender で作った .glb を置くフォルダ
blender_export_models.py   Blender から models/ へ書き出すスクリプト
```

## 動かし方

### PC で確認する
- `index.html` を Chrome でダブルクリックして開くだけで動きます（中に埋め込んだサンプルが表示されます）。
- この方法では `layout.json` や `models/` を自動では読めません。編集した `layout.json` や `.glb`、画像は、画面にまとめてドラッグ&ドロップすると読み込まれます。

### スマホで見る
GitHub Pages などに置いた URL をスマホのブラウザで開くと、タッチ操作の画面になります（iPhone / Android どちらも可）。ジャイロは HTTPS で開いたときだけ使えます（iPhone では最初に許可を求められます）。VR の立体視はできません。

### Quest で動かす（HTTPS が必要）
WebXR は HTTPS でないと動きません。いちばん簡単なのは GitHub Pages です。

1. GitHub にリポジトリを作り、このフォルダの中身をそのまま push する
2. Settings → Pages で main ブランチを公開する
3. Quest のブラウザで `https://<ユーザー名>.github.io/<リポジトリ名>/` を開き、「ENTER VR」を押す

この方法なら `layout.json` と `models/` も自動で読み込まれます。更新したら push して、VR の中で X ボタンを押すと再読み込みされます（反映まで 1 分ほどかかることがあります）。

自宅 PC でサーバーを立てる場合は、`npx http-server` などで配信し、Quest を USB でつないで `adb reverse tcp:8080 tcp:8080` を実行してから、Quest のブラウザで `http://localhost:8080` を開きます（localhost は HTTPS なしでも WebXR が動きます。開発者モードが必要です）。

## 操作

| PC | 内容 |
|---|---|
| クリック → マウス | 視点（Esc で解除） |
| WASD / Shift | 移動 / 速く |
| F | 飛行モード（E / Q で上下、壁を無視） |
| R | layout.json と models を再読み込み |
| P | スタート地点へ |
| H | 操作説明の表示 / 非表示 |

| VR（Quest） | 内容 |
|---|---|
| トリガーを引いて狙う → 離す | テレポート（緑＝行ける、赤＝行けない） |
| 左スティック | 歩く |
| 右スティック左右 | 30° ずつ回転 |
| X ボタン | 再読み込み |
| Y ボタン | スタート地点へ |
| 左手の小さなパネル | FPS・描画回数・三角形数 |

| スマホ | 内容 |
|---|---|
| 左下のスティック | 移動（倒す量で速さが変わる） |
| 画面をスワイプ | 視点 |
| 床をタップ | その場所へテレポート |
| ジャイロ ボタン | スマホの傾きで見回す（押した時の向きが正面） |
| スタートへ / 再読込 | スタート地点へ戻る / layout.json と models を読み直す |

壁は通り抜けず、0.45 m までの段差は登れます。水面には入れません。

## layout.json の書き方

### 座標の決まり
- 単位はメートル。Y が上、スタート時の正面が −Z
- すべての形は **底面の中心** が原点（`pos` の y は床の高さ）
- `rot` は度数で `[x, y, z]`

### settings

| キー | 内容 |
|---|---|
| `spawn`, `spawnYaw` | スタート位置と向き（度） |
| `sky` | 空のグラデーション `top` / `horizon` / `bottom` |
| `fog` | 霧 `color` / `near` / `far` |
| `hemisphere`, `sun` | 環境光と太陽光（色・強さ・位置） |
| `shadows` | PC 表示で影を出すか（VR 中は自動でオフ） |
| `modelDir` | モデルのフォルダ（既定 `models/`） |
| `autoModels` | true なら全オブジェクトについて `models/<名前>.glb` を探す |

### materials
名前を付けて色を定義し、オブジェクトから `"material": "stone"` で使います。

| キー | 内容 |
|---|---|
| `color` | 色 |
| `emissive`, `emissiveIntensity` | 自分で光る色（ランプなど） |
| `opacity` | 透明度（1 未満で半透明） |
| `texture`, `repeat` | 画像テクスチャと繰り返し回数 |
| `unlit` | ライティングを無視して色・画像をそのまま表示 |
| `shimmer` | 水面のようにゆらめかせる |

### objects

| キー | 内容 |
|---|---|
| `name` | 名前（差し替えモデルのファイル名にもなる） |
| `type` | `box` / `cylinder` / `cone` / `sphere` / `stairs` / `plane` / `light` / `model` |
| `size` | `[幅X, 高さY, 奥行Z]` |
| `pos`, `rot` | 位置と回転 |
| `material` または `color` | 見た目 |
| `segments` | 円柱・球の分割数（4 で四角錐の屋根など） |
| `taper` | 円柱の上面の大きさの比率（0 で円錐、1.4 で上が広い器） |
| `steps` | 階段の段数（階段は +Z 側が高い） |
| `offset` | 配置位置からのずれ（向きに合わせて回転する。ランプの頭など） |
| `water` | true で水扱い（歩けない・テレポート不可） |
| `walkable` | false で当たり判定なし |
| `clock` | `hour` / `minute` / `second` で本物の時刻に合わせて回る針 |
| `group` | 同じ group の部品をまとめて 1 つのモデルに差し替える（下記） |
| `model` | 差し替えに使う .glb 名を明示する |
| `unlit`, `lightmap` | 差し替えモデル用の表示設定（下記） |
| `fit` | true なら差し替えモデルを `size` の箱に収まるよう縮尺 |
| `modelScale` | 差し替えモデルの倍率 |

**同じ物をたくさん置く（1 回の描画で済むので軽い）**

```json
"instances": [[7, 0, 7], [-7, 0, 7, 90]]                          // [x, y, z, y回転]
"instances": [{ "pos": [0, 3.8, -12], "rot": [14, 0, 0] }]       // 回転を自由に
"ring": { "count": 8, "radius": 10, "center": [0, 0, 0], "startAngle": 22.5 }  // 円周上、中心を向く
"line": { "count": 6, "from": [-7, 0, -11], "to": [7, 0, -11] } // 直線上に等間隔
"grid": { "count": [4, 3], "spacing": [2, 2], "origin": [0, 0, 0] }
```

`ring` と `line` は配列にすると、複数の列をまとめて書けます。

## Blender モデルへの差し替え

1. Blender でモデルを作る
   - 1 単位 = 1 m、原点は **底面の中心**、正面は **−Y 側**（フロントビューで見える面）
   - オブジェクト名を layout.json の名前に合わせる
2. 選択して `blender_export_models.py` を実行すると、`models/<名前>.glb` に書き出される
   （出力先は `C:\Users\rrrhy\Desktop\work\claude_blender\vr_world\models`。スクリプト冒頭の `OUT_DIR` で変更できます）
3. R キー / X ボタンで再読み込みすると、その名前の仮モデルが置き換わる

差し替えの探し方は `model` → `group` → `name` の順です。例えばサンプルのベンチは `bench_seat` と `bench_back` の 2 部品に `"group": "bench"` が付いているので、`models/bench.glb` を置くと、最初の部品の位置にベンチが 1 つ入り、残りの部品は消えます。ランプ（`lamp`）、木（`tree`）、柱（`column`）、噴水（`fountain`）、塔（`tower`）も同じです。

### きれいで軽い見た目にするコツ
- **光と影は Blender でベイクする**：Cycles で「結合（Combined）」をテクスチャにベイクし、layout.json 側でそのオブジェクトに `"unlit": true` を付けると、リアルタイムの照明なしで柔らかい陰影が出ます。Quest では一番効く方法です。
- 2 つ目の UV にライトマップを作った場合は `"lightmap": "lightmaps/xxx.png"` で指定できます。
- 細かい凹凸や文字はポリゴンではなくテクスチャで表現する。
- テクスチャは 1K〜2K。さらに軽くするなら `npx @gltf-transform/cli etc1s in.glb out.glb` で KTX2 に圧縮できます（読み込みには対応済み）。

## 性能の目安（Quest 3 単体）

| 項目 | 目安 |
|---|---|
| FPS | 72 以上を保つ（左手パネルが赤なら重い） |
| 描画回数 | 100〜200 回まで |
| 三角形 | 画面内で 30〜50 万まで |
| 点光源（`light`） | 2〜4 個まで。ランプは `emissive` で光って見せる |

サンプルの「苔の中庭」は描画 40 回前後・三角形 1 万弱なので、まだかなり余裕があります。

## 注意
- 自動差し替えを有効にしていると、モデルがない名前の .glb を探しに行くため、ブラウザのコンソールに 404 が出ます。動作には影響しません。気になる場合は settings の `autoModels` を false にして、差し替えたいオブジェクトにだけ `model` か `group` を書きます。
- Three.js は CDN（jsDelivr）から読み込むため、インターネット接続が必要です。
