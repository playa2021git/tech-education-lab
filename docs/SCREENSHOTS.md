# 画面写真の記録

すべてポータル内に保存。既存画像2点は元資料から縮小・WebP変換。ローカルの画像はChromiumの1600×900で撮影。拡大すると教材の操作部を読める。掲載画面に生徒や学校の個人情報がないことを目視し、ログインや機材の設定変更は行っていない。

| 教材 | 出典・撮影対象 | コミット | 撮影日 | 内容 |
|---|---|---|---|---|
| Block2Script | [元画像](https://github.com/playa2021git/block2script/blob/1f5de5fe6a85cd121178310c969f26665d0d7560/docs/permission-assets/03-script-to-block.png) | [`1f5de5fe6a`](https://github.com/playa2021git/block2script/tree/1f5de5fe6a85cd121178310c969f26665d0d7560) | 記載なし | 既存の公開用ビルド検証資料。撮影日未記載。 |
| 木工製作ナビ＋ | [元画像](https://github.com/playa2021git/mokko-navi-plus/blob/680eeff82cce15b8ca1e3c2c84126660e9629ded/docs/3d-workspace.png) | [`680eeff82c`](https://github.com/playa2021git/mokko-navi-plus/tree/680eeff82cce15b8ca1e3c2c84126660e9629ded) | 記載なし | README掲載の作品例F。撮影日未記載。 |
| デジタル実験室 DIGITAL LAB | `http://127.0.0.1:4370/digital-lab/#rgb-color` | [`4da53737fe`](https://github.com/playa2021git/digital-lab/tree/4da53737fe87b17ebed0e395d5be8e6a3dde14ec) | 2026-12-11 | ローカル再現：RGB・色数の実験。 |
| くるまのCO₂e実験室 | `http://127.0.0.1:4370/EV-Life-Cycle-Assessment-Calculator/#results` | [`8cf642d419`](https://github.com/playa2021git/EV-Life-Cycle-Assessment-Calculator/tree/8cf642d419206e1a0ecf33251a67325f723ff1d4) | 2026-12-11 | ローカル再現：既定条件の比較結果。車両写真のない範囲。 |
| RE:INVENT LAB — 再発明 | `http://127.0.0.1:4370/reinvent-manual/#workbench` | [`283f0845ee`](https://github.com/playa2021git/reinvent-manual/tree/283f0845eebf0c23538012235c18c0703bf2289a) | 2026-12-11 | ローカル再現：明るさによる通知の例。 |
| おうちの電気シミュレーター | `http://127.0.0.1:4370/Home-Power-Simulator/` | [`29f39bcfe7`](https://github.com/playa2021git/Home-Power-Simulator/tree/29f39bcfe74ee8dad4a299b44589df54c07ce5f7) | 2026-12-11 | ローカル再現：家電操作パネル。 |
| 日本家屋耐震シミュレーター | `http://127.0.0.1:4370/japanese-house-earthquake-sim/` | [`b3fbfb6df8`](https://github.com/playa2021git/japanese-house-earthquake-sim/tree/b3fbfb6df832448c0763f4ad7ba14ccbb69cb14c) | 2026-12-11 | ローカル再現：初期状態の筋交いエディタと3D家屋。 |
| 歯車回転速度シミュレーター | `http://127.0.0.1:4370/GearSpeedSimulator/` | [`06a7a2a3a8`](https://github.com/playa2021git/GearSpeedSimulator/tree/06a7a2a3a8d19c199aa9d9e9ab5dbd5398e37cc2) | 2026-12-11 | ローカル再現：歯車を4枚に設定。 |
| 立体グリグリ custom | `http://127.0.0.1:4370/rittai-guriguri-custom/` | [`94737fdfe6`](https://github.com/playa2021git/rittai-guriguri-custom/tree/94737fdfe6458465e6fde7600b3654e4ce4f0545) | 2026-12-11 | ローカル再現：原作 川俣 純「立体グリグリ」、改変版 custom、CC BY 4.0。 |
| センサークイズ | `http://127.0.0.1:4370/sensor-quiz/` | [`441bb71f8c`](https://github.com/playa2021git/sensor-quiz/tree/441bb71f8c98bab637d74cd696e7974109654352) | 2026-12-11 | ローカル再現：導入のモード選択。出典はIMAGE_ASSETS.md。 |
| 材料の組み合わせ探究 | `http://127.0.0.1:4370/materials-research-guide/` | [`188bed40d6`](https://github.com/playa2021git/materials-research-guide/tree/188bed40d677968f14d424ec1c189b123371b201) | 2026-12-11 | ローカル再現：課題の説明と構成。見本の写真を含まない範囲。 |

## 仮サムネイル

- プロンプトメーカー、RIVET SHIFT：ローカル画面を確認したが、教材本体の再掲載条件を確認できていない。
- 太陽光発電シミュレーター：ローカルでは地図に必要な外部ライブラリが初期化できず、操作画面を確認できていない。
- YOLO：対象コミットに既存画面写真がなく、モデルと許可されたテスト入力を備えた画面撮影は未実施。

Block2Scriptは `npm ci` がロックファイルの不整合で止まったため、既存の検証画面を採用した。

## 撮り直すとき

PlaywrightとPillowをインストールし、取得したコミットをローカルで配信する。例： `python scripts/capture.py http://127.0.0.1:4370/digital-lab/#rgb-color /tmp/digital-lab.webp --ready "#rgb-result"`。画像の内容と権利を確認してから差し替え、データと本記録に出典を反映する。
