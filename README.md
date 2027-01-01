# ことぺた サポート・利用者案内

「ことぺた」は x.com の投稿・返信・引用に、自分で用意したスタンプ画像を本文に合わせて選んで添付する Chrome 拡張機能です。投稿ボタンや返信ボタンを自動で押すことはありません。DM は対象外です。

「ことぺた」は X Corp. が提供・承認・後援するものではありません。

- プライバシーポリシー: [PRIVACY.md](PRIVACY.md)
- お問い合わせ先: developer@u-kt.com

## 使い始めの手順

インストール直後のことぺたにはスタンプ画像は入っていません。次の順に設定してください。

1. ことぺたの設定画面（options.html）を開きます。
2. 冒頭の「スタンプ候補のための本文の利用」で用途と送信先を確認し、「上記の本文の利用と送信に同意する」にチェックを入れて「同意を保存」を押します。
3. 「画像セット」欄で画像セットを追加します。バージョン 2.1.0 以降では公開 GitHub リポジトリを登録するか、自分の画像セットの ZIP ファイルを手動で読み込む方式（手動 ZIP）を使えます。バージョン 2.0.4 では手動 ZIP を使います。ZIP ファイルはドラッグ＆ドロップでも追加できます。一覧に追加されたことを確認します。
4. x.com を開くか再読み込みし、投稿・返信・引用の入力欄に本文を入力すると候補が最大 5 枚並びます。

API キーを設定しなくても、Chrome 内だけで動く「キーワード照合」で候補表示と添付を利用できます。

## 公開 GitHub リポジトリからの登録と自動更新

バージョン 2.0.4 までは手動 ZIP のみに対応していました。バージョン 2.1.0 では既存の手動 ZIP を残したまま、公開 GitHub リポジトリからの登録と自動更新を追加しています。

公開 GitHub リポジトリの登録と自動更新では、トークン登録、GitHub ログイン、外部中継サーバーを使いません。

### 登録手順

1. ことぺたの設定画面（options.html）を開き、「画像セット」欄を表示します。
2. 公開 GitHub リポジトリを入力します。
3. 「GitHub から追加」を押します。
4. 初回の追加または更新時のみ Chrome の権限確認ダイアログが開きます。次の接続先へのアクセスを許可してください。
   - https://api.github.com/*
   - https://raw.githubusercontent.com/*

指定できる形式は次のとおりです。

- owner/repo
- https://github.com/owner/repo
- https://github.com/owner/repo/tree/<branch>/...
- https://github.com/owner/repo/blob/<branch>/.../stamp-set.json

tree または blob を含む URL では、tree や blob の直後の 1 区切りをブランチ名として扱います。スラッシュを含まないブランチ名（main など）はそのまま指定できます。スラッシュを含むブランチ名はスラッシュを %2F に URL エンコードして指定してください。

入力できる形式の例は次のとおりです。

- u-ichi/u1pengin
- https://github.com/u-ichi/u1pengin

### 更新確認のタイミングとエラー時の扱い

ことぺたは常時動く定期タイマー（alarms 権限）を使いません。次のタイミングでバックグラウンドで差分を確認し、スタンプの追加・更新・削除を同期します。

- 設定画面（options.html）で「GitHub から追加」を押したとき
- 設定画面（options.html）で「今すぐ更新」を押したとき（再開予定時刻が記録されている間は通信しません）
- 前回の確認から 60 分以上経過した状態で設定画面（options.html）を開いた（読み込んだ）とき
- 前回の確認から 60 分以上経過した状態で同意済みの x.com のスタンプ一覧を読み込むとき（ページ表示時、タブに戻ったとき、スタンプを選択したとき）

開いたままの設定画面（options.html）タブへ別タブから戻るだけでは更新を確認しません。

GitHub API の利用制限（レート制限）に達して再開予定時刻（retryAfter）が記録されている間は、再開予定時刻を過ぎるまで自動確認だけでなく設定画面（options.html）の「今すぐ更新」を押しても GitHub へ通信しません。

通信エラー、GitHub API の利用制限（レート制限）、404、通信許可の取り消し、形式不正が起きても、Chrome 内に保存済みの正常なスタンプ画像は削除しません。

### 手動 ZIP との併用

同じ id を持つ画像セットの切り替え動作は次のとおりです。

- 手動 ZIP で登録済みの id と同じ id の公開 GitHub リポジトリを追加すると、有効状態と追加日時を引き継いで自動更新に切り替わります。
- 自動更新中の画像セットと同じ id の手動 ZIP を読み込むと、自動更新を解除して手動 ZIP に切り替わります。
- 別の GitHub リポジトリで既に登録済みの id と同じ id を持つ異なる GitHub リポジトリは、上書き防止のため追加できません。

### 非公開リポジトリの扱い

非公開リポジトリはバージョン 2.1.0 時点では未対応です。非公開リポジトリで管理しているスタンプを使う場合は手動 ZIP を読み込んでください。

## 画像セットの作成と配布

手動 ZIP と公開 GitHub リポジトリのどちらでも、設定ファイル stamp-set.json と、そこから相対パスで指定した PNG または WebP 画像を同じ構成で用意します。

```text
my-stamps/
├── stamp-set.json
└── images/
    ├── ohayo.png
    └── arigato.png
```

stamp-set.json（UTF-8）の最小構成例は次のとおりです。

```json
{
  "format": "stamp-set",
  "version": 1,
  "id": "my-stamps",
  "name": "マイスタンプ",
  "stamps": [
    {
      "id": "ohayo",
      "file": "images/ohayo.png",
      "label": "おはよう",
      "use": "朝の挨拶に。",
      "keywords": ["おはよ", "朝"],
      "group": "挨拶"
    },
    {
      "id": "arigato",
      "file": "images/arigato.png",
      "label": "ありがとう"
    }
  ]
}
```

### 公開 GitHub リポジトリでの配布

公開 GitHub リポジトリに stamp-set.json と画像ファイルを置くだけで配布と自動更新ができます。任意のブランチやサブディレクトリに置く場合も、tree または blob を含む URL を設定画面（options.html）に入力すれば登録できます。スラッシュを含むブランチ名はスラッシュを %2F に URL エンコードして指定してください。

### 手動での ZIP ファイル作成と読み込み

画像ファイルだけを圧縮した ZIP ファイルは読み込めません。stamp-set.json と画像ファイルを 1 つの ZIP ファイルにまとめてください。

- 画像形式は PNG または WebP です。
- 1 枚 5 MB まで、1 セット 1〜200 枚、ZIP 全体 50 MB まで、展開後の合計 200 MB までです。
- 圧縮方式は無圧縮 store または deflate で、パスワードなしで作成します。
- 同じ id の ZIP ファイルを読み込むと画像セットを上書き更新できます。

## バージョン 2.1.0 の権限と通信・保存データ

### manifest.json の権限

- version は 2.1.0 です。
- optional_host_permissions に https://api.github.com/* と https://raw.githubusercontent.com/* の 2 件を追加しています。
- 手動 ZIP のみを使う利用者には GitHub 向けの通信許可を求めません。設定画面（options.html）で公開 GitHub リポジトリを追加または更新するときだけ Chrome の権限確認ダイアログで許可を求めます。

次の項目は変更していません。

- permissions: storage
- host_permissions: https://api.typesafe.ai/* と https://api.openai.com/*
- content_scripts: https://x.com/*
- web_accessible_resources: https://x.com/*

### バックグラウンド処理の受付範囲

バックグラウンド処理（src/background.js）は同じ拡張機能 ID からのメッセージを受け付けます。

- https://x.com/ で始まるページから受け付けるメッセージ: 候補選定（judge）、画像取得（images）、スタンプ一覧取得（stamps）、設定画面を開く要求（options）、設定取得（settings）
- 設定画面（options.html）から受け付けるメッセージ: addGithubSet、syncGithubSet、syncDueGithubSets

### 公開 GitHub リポジトリとの通信

公開 GitHub リポジトリの追加と更新では、次の通信先へのみ HTTPS GET で通信します。どちらの通信も credentials: "omit" で行い、Cookie や認証ヘッダーを送信しません。

- https://api.github.com/repos/<owner>/<repo>/contents/... へ Accept: application/vnd.github+json ヘッダーを付けてアクセスし、リポジトリの内容を確認します。取得元の直下（ルートまたは指定サブディレクトリ）を確認するときに前回の ETag があれば、If-None-Match ヘッダーも送信します。
- https://raw.githubusercontent.com/... へアクセスし、stamp-set.json と新規・変更された画像ファイルのみを取得します。

x.com の入力本文、返信先本文、API キー、その他の利用者データを api.github.com と raw.githubusercontent.com へ送信することは一切ありません。

### Chrome 内の保存データ

公開 GitHub リポジトリから登録した画像セットについてのみ、Chrome 内の IndexedDB（stampost の sets ストア）に取得元情報として source を保存します。source には kind、transport、owner、repo、branch、path、rootEtag、manifestRevision、dirRevisions、fileRevisions、syncState を含みます。

ことぺたは対象の画像セットを削除するまで、または同じ id の手動 ZIP で上書きして source が null になるまで source を保存します。

バージョン 2.0.4 で登録した画像セットの保存データには source プロパティ自体が存在しません。バージョン 2.1.0 以降で手動 ZIP を読み込んだ画像セットでは source が null になります。
