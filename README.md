# TECH EDUCATION LAB

近藤昌也が開発する中学校技術科のデジタル教材と、教材を組み合わせた授業構想を紹介するポートフォリオです。代表教材5点を含む14教材を掲載し、分野・タグ・キーワードで探せます。

## ローカルで見る

リポジトリの親ディレクトリで次を実行し、`http://127.0.0.1:4371/tech-education-lab/` を開きます。別名でクローンした場合はURLをディレクトリ名に合わせてください。

```sh
python3 -m http.server 4371
```

本番配信にはHTML、CSS、JavaScript、画像などのコミット済み静的ファイルを使います。Node.jsや本番ビルドは不要です。

## 更新する

- 教材を追加・編集するには `data/projects.json` を変更します。URLに使う `id` は一意とし、公開後は維持してください。
- 代表教材は `featured` と `featuredOrder`、ライブラリの順序は `displayOrder` で指定します。
- 授業構想、開発者プロフィール、関連技術資料はそれぞれ `data/practices.json`、`data/profile.json`、`data/resources.json` を編集します。
- スクリーンショットは `assets/screenshots/` に入れ、出典と寸法を記録します。詳しくは[メンテナンス手順](docs/MAINTENANCE.md)をご覧ください。
- 編集後に `python3 scripts/generate.py` を実行し、生成されたHTML・サイトマップをデータと一緒にコミットします。

## 検証する

```sh
python3 scripts/validate.py
```

ブラウザテストと画像記録は、ローカル配信を起動して別の端末で実行します。既存のChromiumを使用する場合は `CHROMIUM_PATH` で実行ファイルを指定できます。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install playwright Pillow
python -m playwright install chromium
python scripts/browser_check.py --screenshots qa-output
```

## GitHub Pagesに公開する

1. 作業ブランチのPRをレビューし、[公開前チェックリスト](docs/PUBLICATION_CHECKLIST.md)を確認します。
2. 管理者がPRをマージしてから、リポジトリの **Settings → Pages → Build and deployment** を開きます。
3. **Deploy from a branch** を選択し、**main / (root)** を指定して保存します。
4. デプロイ後に [公開予定URL](https://playa2021git.github.io/tech-education-lab/) と教材詳細の直接アクセスを確認します。

## ライセンスと現時点の制約

ポータルのコードは [MIT License](LICENSE) です。紹介文と教材画像の扱いは[クレジット・権利表記](docs/CREDITS.md)をご覧ください。公開教材ホストへの接続が検証環境で拒否されたため、各教材の公開動作は未確認です。初期状態では、各教材の詳細ページからGitHubに進めます。確認済みの教材はデータの状態を更新することで公開教材を直接開けます。[検証報告](docs/VALIDATION.md)

## 公開用AIスキル
公開用の本文は skills/ の4本のTXT、見出しと共有先は data/skills.json にあります。共有先がないときも全文コピーと保存ができます。個人アカウントの共有URLを確認後、該当する shareUrl に設定し、再生成します。編集用URL、非公開の資料、授業用GemのURLは登録しません。Skillの入力上限や外部URLの自動取得は前提にしていません。

マニュアル、デバイスガイド、プロンプトメーカーへの公開リンクには via=lab を付けます。これは案内先を切り替えるパラメータで、アクセス制御は各サービスの共有設定に従います。公開用プロンプトの下書きは学校向けの通常経路と別の保存キーを使います。demoStatus の published はPagesの配信と手元での動作を確認し、公開URLでの実操作は未確認の状態です。
