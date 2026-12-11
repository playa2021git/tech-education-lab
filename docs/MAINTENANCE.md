# メンテナンス手順

1. 追加する教材のREADME、公開URL、ソース、ライセンス、第三者素材を確認します。調査したコミットと日付を `sourceReferences`、`lastVerified` に記録し、教育的な読み取りは「設計意図」や「授業での活用提案」として書きます。
2. `data/projects.json` に既存項目を参考に一意の `id` と `displayOrder` を設定します。分野やタグは既存の表記を優先します。生物育成は教材が追加されると分野フィルターに表示されます。
3. 公開ページで主要機能を試します。動作が確認できたときだけ `demoUrl` を確認済みのHTTPS URL、`demoStatus` を `verified` にします。候補のままの場合は `unverified` とします。
4. 権利と個人情報を確認できた場合はWebPの画面写真を配置します。`screenshot` と `screenshots` にファイル・代替テキスト・寸法、`screenshotSource` にURL、コミット、撮影日と短い出典説明を設定します。小さい表示用に768×432のWebPも用意できる場合は `thumbnail` に指定します。撮影日が分からない既存画像は `null` とします。撮影の詳細は[画面写真の記録](SCREENSHOTS.md)を参照してください。
5. 掲載内容を更新したら `python3 scripts/generate.py` → `python3 scripts/validate.py` を実行します。既存の教材IDを削除する場合は、対応する詳細ページも削除し、共有済みURLの取り扱いを決めてください。HTMLの生成ファイルは手で修正せず、`scripts/generate.py` を編集します。
6. 代表教材の順番を変更した場合は、先頭3件の画像がヒーローにも表示されることを確認します。授業構想・関連技術資料の関連先には教材IDを使います。
