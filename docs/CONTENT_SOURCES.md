# 調査記録

調査日：2026-12-11。各リポジトリを読み取り専用で取得し、README、エントリーポイント、ライセンスまたは第三者素材の記載を確認した。GitHub APIのリポジトリ情報で掲載中の全21件がpublicであることを確認した。

主要14教材はいずれもGitHub API上でPagesが有効。ただし公開ホスト `playa2021git.github.io` へのHTTPS接続がクラウドプロキシで403となり、実際のURL・画面・主要操作のライブ検証は未実施。教材リンクは全件「公開未確認」とした。画像の確認結果は[画面写真の記録](SCREENSHOTS.md)を参照。

2026-12-15 更新。Block2Script V2 は利用者が公開版でカメラ入力と仮想サーボの連動を確認済み。教材の起動先とソースをV2に変更した。

| 教材リポジトリ | 調査コミットのREADME | Pages設定 | ライセンス・補足 |
|---|---|---|---|
| block2script-v2 | [`255e792a9c`](https://github.com/playa2021git/block2script-v2/blob/255e792a9c100cab9c21eec1bacbf5a6dcbff933/README.md) | 有効 | AGPL-3.0-only。上流・第三者素材の条件はTHIRD_PARTY_NOTICES.mdを参照。 |
| mokko-navi-plus | [`680eeff82c`](https://github.com/playa2021git/mokko-navi-plus/blob/680eeff82cce15b8ca1e3c2c84126660e9629ded/README.md) | 有効 | CC BY 4.0。Three.js等はTHIRD_PARTY_LICENSES.mdを参照。 |
| digital-lab | [`4da53737fe`](https://github.com/playa2021git/digital-lab/blob/4da53737fe87b17ebed0e395d5be8e6a3dde14ec/README.md) | 有効 | MIT |
| EV-Life-Cycle-Assessment-Calculator | [`8cf642d419`](https://github.com/playa2021git/EV-Life-Cycle-Assessment-Calculator/blob/8cf642d419206e1a0ecf33251a67325f723ff1d4/README.md) | 有効 | MIT（コード）。データ・車両写真はLICENSE-NOTES.mdを参照。 |
| reinvent-manual | [`283f0845ee`](https://github.com/playa2021git/reinvent-manual/blob/283f0845eebf0c23538012235c18c0703bf2289a/README.md) | 有効 | MIT |
| block2script-prompt-builder | [`0887547010`](https://github.com/playa2021git/block2script-prompt-builder/blob/0887547010d2a54c8533dede2bf6f0484c4a4423/README.md) | 有効 | 明示された包括ライセンスは未確認 |
| rivet-shift | [`c95a1bc803`](https://github.com/playa2021git/rivet-shift/blob/c95a1bc80397c5b244956c2bd340fdc7ddfdb061/README.md) | 有効 | 教材本体は未確認。同梱Three.jsはMIT。 |
| Home-Power-Simulator | [`29f39bcfe7`](https://github.com/playa2021git/Home-Power-Simulator/blob/29f39bcfe74ee8dad4a299b44589df54c07ce5f7/README.md) | 有効 | MIT |
| solar-area-power-simulator | [`d5431d5ada`](https://github.com/playa2021git/solar-area-power-simulator/blob/d5431d5adaf898d700798371604f133fb5f86e16/README.md) | 有効 | MIT。地図・外部ライブラリはそれぞれの利用条件に従う。 |
| japanese-house-earthquake-sim | [`b3fbfb6df8`](https://github.com/playa2021git/japanese-house-earthquake-sim/blob/b3fbfb6df832448c0763f4ad7ba14ccbb69cb14c/README.md) | 有効 | MIT |
| GearSpeedSimulator | [`06a7a2a3a8`](https://github.com/playa2021git/GearSpeedSimulator/blob/06a7a2a3a8d19c199aa9d9e9ab5dbd5398e37cc2/README.md) | 有効 | MIT。描画にThree.jsを使用。 |
| rittai-guriguri-custom | [`94737fdfe6`](https://github.com/playa2021git/rittai-guriguri-custom/blob/94737fdfe6458465e6fde7600b3654e4ce4f0545/README.md) | 有効 | CC BY 4.0 |
| sensor-quiz | [`441bb71f8c`](https://github.com/playa2021git/sensor-quiz/blob/441bb71f8c98bab637d74cd696e7974109654352/README.md) | 有効 | MIT（コード）。画像素材はIMAGE_ASSETS.md等を参照。 |
| materials-research-guide | [`188bed40d6`](https://github.com/playa2021git/materials-research-guide/blob/188bed40d677968f14d424ec1c189b123371b201/README.md) | 有効 | MIT（コード） |
| reinvent-device-guide | [`f6f69849ac`](https://github.com/playa2021git/reinvent-device-guide/blob/f6f69849ac4c42f65a7cf3b95b14878ce2ccd415/README.md) | 有効 | MIT |
| pxt-mini-scales | [`d86fe57a2a`](https://github.com/playa2021git/pxt-mini-scales/blob/d86fe57a2a47f931e5fe527e167c99cccb87e488/README.md) | 無効 | MIT |
| microbit-more-mini-scales | [`4d0b5262ae`](https://github.com/playa2021git/microbit-more-mini-scales/blob/4d0b5262ae7fcbd812dc956742a065714bc6d749/README.md) | 無効 | MIT |
| microbit-more-unit-vibrator | [`cb8ed84cc9`](https://github.com/playa2021git/microbit-more-unit-vibrator/blob/cb8ed84cc9f27bfc6d4795d59195eb560b9a8fd3/README.md) | 無効 | MIT |
| xcratch-grove-mini-motor | [`4c3695bf1e`](https://github.com/playa2021git/xcratch-grove-mini-motor/blob/4c3695bf1e301beebcc2e89e501de09ab9612932/README.md) | 有効 | MIT |
| Chromebook-Video-Recorder | [`98ec467867`](https://github.com/playa2021git/Chromebook-Video-Recorder/blob/98ec467867edeba115239ffb19c90bc96f8d920b/README.md) | 有効 | MIT |
| sb3-changer | [`5585de76ab`](https://github.com/playa2021git/sb3-changer/blob/5585de76abf869261d011eb692812c2f7a64cb22/README.md) | 有効 | リポジトリ全体のライセンス表記は未確認 |

公開デモの到達確認と、カメラ・マイク・外部マップ・実機を使う端末固有の挙動は別途確認が必要。授業の実施歴や成果はこの調査から判定せず、授業構想として掲載した。

## 2026-12-19 V3 更新
上の表は旧版調査の記録。現行のBlock2Script、再発明、プロンプトメーカーの出典と確認版は data/projects.json に記録。V3の公開辞書と仮想基板で、公開用の指示文に含めた音楽、重量、無線のScriptの検証を実施。個人のGeminiスキル共有リンクは未登録。
