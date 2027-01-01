# ことぺた サポート・利用者案内

「ことぺた」は x.com の投稿・返信・引用に、自分で用意したスタンプ画像を本文に合わせて選んで添付する Chrome 拡張機能です。投稿ボタンや返信ボタンを自動で押すことはありません。DM は対象外です。

「ことぺた」は X Corp. が提供・承認・後援するものではありません。

- 提供者: u-ichi
- プライバシーポリシー: [PRIVACY.md](PRIVACY.md)
- お問い合わせ先: developer@u-kt.com

## 対象バージョン

| バージョン | 公開状況 | 対応する画像セットの登録方式 |
|---|---|---|
| バージョン 2.0.4 | Chrome ウェブストアで審査中 | 手動 ZIP のみ |
| バージョン 2.1.0 | Chrome ウェブストア未公開（配布 ZIP を手動インストール） | 手動 ZIP、公開 GitHub リポジトリからの自動更新（取得経路 public-api） |
| バージョン 2.2.0 | Chrome ウェブストア未公開（配布 ZIP を手動インストール。2.0.4 の審査結果が出た後にストアへ出す予定で、時期は未定） | 手動 ZIP、公開 GitHub リポジトリからの自動更新（public-api）、非公開 GitHub リポジトリからの自動更新（取得経路 browser-session） |

## 使い始めの手順

インストール直後のことぺたにはスタンプ画像は入っていません。次の順に設定してください。

1. ことぺたの設定画面（options.html）を開きます。
2. 冒頭の「スタンプ候補のための本文の利用」で用途と送信先を確認し、「上記の本文の利用と送信に同意する」にチェックを入れて「同意を保存」を押します。
3. 「画像セット」欄で画像セットを追加します。バージョン 2.0.4 では自分の画像セットの ZIP ファイルを手動で読み込む方式（手動 ZIP）を使います。バージョン 2.1.0 では手動 ZIP と公開 GitHub リポジトリの登録を使えます。バージョン 2.2.0 ではそれらに加えて非公開 GitHub リポジトリの登録を使えます。ZIP ファイルはドラッグ＆ドロップでも追加できます。一覧に追加されたことを確認します。
4. x.com を開くか再読み込みし、投稿・返信・引用の入力欄に本文を入力すると候補が最大 5 枚並びます。

API キーを設定しなくても、Chrome 内だけで動く「キーワード照合」で候補表示と添付を利用できます。

## GitHub リポジトリからの登録と自動更新

バージョン 2.0.4 までは手動 ZIP だけに対応していました。バージョン 2.1.0 では手動 ZIP を残したまま、公開 GitHub リポジトリからの自動更新をトークン登録と GitHub ログインなしで利用できるようにしました。バージョン 2.2.0 ではさらに、非公開 GitHub リポジトリもトークン登録なしで、その Chrome の GitHub のログイン状態を使って自動更新できるようにします。

公開リポジトリは今までどおり public-api で取得します。公開リポジトリとして見つからなかったリポジトリだけを、利用者が「非公開リポジトリとして追加」を押したときに browser-session で取得します。Chrome ウェブストアに出しているのは審査中のバージョン 2.0.4 だけです。バージョン 2.1.0 とバージョン 2.2.0 はストアに出しておらず、配布 ZIP を手動でインストールして使います。バージョン 2.2.0 はバージョン 2.0.4 の審査結果が出た後にストアへ出す予定で、時期は決まっていません。バージョン 2.1.0 を利用中に非公開リポジトリのスタンプを使いたい場合は手動 ZIP を読み込んでください。

設定画面（options.html）の「画像セット」欄には次の案内を表示しています。

- 「GitHub リポジトリまたは zip から画像セットを追加できます。画像はこの Chrome の中だけに保存し、判定のときも外へ送りません。」
- 「GitHub から追加するときは初回のみ Chrome が api.github.com と raw.githubusercontent.com への通信許可を求めます（画像セットの取得にのみ使用します）。」
- 「非公開リポジトリは、この Chrome で GitHub にログインしていれば追加できます。公開リポジトリとして見つからなかったときに出る「非公開リポジトリとして追加」を押すと、Chrome が github.com への通信許可も求めます。この許可はログイン中の GitHub アカウントが読めるすべてのリポジトリに及びますが、ことぺたが読むのは指定したリポジトリの stamp-set.json と画像だけです。」

### 指定できるリポジトリの形式

入力欄「GitHub リポジトリから自動更新」に指定できる形式は公開リポジトリと非公開リポジトリで共通です。

- owner/repo
- https://github.com/owner/repo
- https://github.com/owner/repo/tree/<branch>/...
- https://github.com/owner/repo/blob/<branch>/.../stamp-set.json

tree または blob を含む URL では、tree や blob の直後の 1 区切りをブランチ名として扱います。スラッシュを含まないブランチ名（main など）はそのまま指定できます。スラッシュを含むブランチ名はスラッシュを %2F に URL エンコードして指定してください。

公開リポジトリで入力できる形式の例は次のとおりです。

- u-ichi/u1pengin
- https://github.com/u-ichi/u1pengin

### 公開 GitHub リポジトリの登録手順（バージョン 2.1.0 以降）

公開 GitHub リポジトリの登録と自動更新では、トークン登録、GitHub ログイン、外部中継サーバーを使いません。

1. ことぺたの設定画面（options.html）を開き、「画像セット」欄を表示します。
2. 入力欄「GitHub リポジトリから自動更新」に公開 GitHub リポジトリを入力します。
3. 「GitHub から追加」を押します。
4. 初回の追加または更新時のみ Chrome の権限確認ダイアログが開きます。https://api.github.com/* と https://raw.githubusercontent.com/* へのアクセスを許可してください。

### 非公開 GitHub リポジトリの登録手順（バージョン 2.2.0 以降）

非公開リポジトリを追加する前に、Chrome の通信許可の範囲を確認してください。「非公開リポジトリとして追加」を押すと、Chrome が https://github.com/* への通信許可を求めます。この許可はログイン中の GitHub アカウントが読めるすべてのリポジトリに及びますが、ことぺたが読むのは指定したリポジトリの stamp-set.json と画像だけです。許可しなければ github.com へ通信しません。

ことぺたは cookies 権限を持たず、Cookie の値を読まず、保存もしません。トークンも使わず、保存もしません。

追加する Chrome で GitHub にログインした状態で、次の手順で追加してください。

1. 設定画面（options.html）の「GitHub リポジトリから自動更新」にリポジトリを入力し、「GitHub から追加」を押します。初回のみ Chrome が api.github.com と raw.githubusercontent.com への通信許可を求めます。
2. 公開リポジトリとして見つからないと、状態の文が「公開リポジトリとして見つかりませんでした。非公開リポジトリなら「非公開リポジトリとして追加」を押してください。この Chrome の GitHub のログイン状態で読み込みます。」になり、「非公開リポジトリとして追加」が出ます。
3. 「非公開リポジトリとして追加」を押すと、Chrome の確認画面に「「ことぺた」が追加の許可をリクエストしています。」「次の権限へのアクセス要求:」「github.com 上にある自分のデータの読み取りと変更」と表示されます。許可すると取得が始まります。許可しなければ github.com へ通信しません。
4. 取得できると一覧に画像セットが追加され、行に「GitHub（非公開）: <owner>/<repo> ・ ブランチ: … ・ フォルダ: … ・ 自動更新中（確認日時: …）」が表示されます。
5. リポジトリが見つからないか、ログイン中の GitHub アカウントに読む権限が無いときは「リポジトリ、ブランチ、フォルダ、または stamp-set.json が見つからないか、この Chrome でログイン中の GitHub アカウントに読む権限がありません。」と表示されます。

追加後に「今すぐ更新」を押したとき、変更が無ければ「「<画像セットの名前>」に変更はありません。」と表示されます。

画像を差し替えた後に「今すぐ更新」を押すと変わった画像だけを取得し、たとえば 3 枚中 1 枚を差し替えた後は「（3 枚）を更新しました。取得した画像は 1 枚です。」と表示されます。

### ログアウト中の動作と対処（バージョン 2.2.0 以降）

非公開リポジトリの取得要求に対して github.com が「見つからない（404）」を返したときだけ、ことぺたはログイン中かを見分けるために https://github.com/login に HTTPS GET を 1 回送ります。転送は追わず、応答の本文は読みません。

ログアウト中と判断したときは、一覧に「この Chrome で GitHub にログインしていないため取得できません。github.com にログインしてから、もう一度追加するか「今すぐ更新」を押してください。」と表示します。保存済みの正常なスタンプ画像は削除しません。

この Chrome で github.com にログインしてから、リポジトリをもう一度追加するか「今すぐ更新」を押してください。

### 更新確認のタイミングとエラー時の扱い

ことぺたは常時動く定期タイマー（alarms 権限）を使いません。公開リポジトリと非公開リポジトリのどちらも、次のタイミングでバックグラウンドで差分を確認し、スタンプの追加・更新・削除を同期します。

- 設定画面（options.html）で「GitHub から追加」を押したとき
- 設定画面（options.html）で「今すぐ更新」を押したとき（再開予定時刻が記録されている間は通信しません）
- 前回の確認から 60 分以上経過した状態で設定画面（options.html）を開いた（読み込んだ）とき
- 前回の確認から 60 分以上経過した状態で同意済みの x.com のスタンプ一覧を読み込むとき（ページ表示時、タブに戻ったとき、スタンプを選択したとき）

開いたままの設定画面（options.html）タブへ別タブから戻るだけでは更新を確認しません。

非公開リポジトリでブランチを指定していない画像セットは、リポジトリに新しいコミットが無ければ stamp-set.json の要求 1 回で確認を終えます。コミットがあったときと、ブランチを指定した画像セットは、画像 1 枚ごとに If-None-Match 付きの要求を同時に 6 件まで送り、変わった画像だけを受け取ります。

GitHub の利用制限（公開リポジトリでは GitHub API のレート制限、非公開リポジトリでは HTTP 429）に達して再開予定時刻（retryAfter）が記録されている間は、再開予定時刻を過ぎるまで自動確認だけでなく設定画面（options.html）の「今すぐ更新」を押しても GitHub へ通信しません。

通信エラー、利用制限、404、ログアウト中、通信許可の取り消し、形式不正が起きても、Chrome 内に保存済みの正常なスタンプ画像は削除しません。

### 手動 ZIP と公開・非公開の切り替え

同じ id を持つ画像セットの切り替え動作は次のとおりです。

- 手動 ZIP で登録済みの id と同じ id の公開 GitHub リポジトリを追加すると、有効状態と追加日時を引き継いで自動更新に切り替わります。
- 公開リポジトリとして登録した画像セットを同じリポジトリで「非公開リポジトリとして追加」すると、削除せずに非公開リポジトリの取得に切り替わります。有効状態と追加日時を引き継ぎます。
- 自動更新中の画像セットと同じ id の手動 ZIP を読み込むと、自動更新を解除して手動 ZIP に切り替わります。
- 別の GitHub リポジトリで既に登録済みの id と同じ id を持つ異なる GitHub リポジトリは、上書き防止のため追加できません。

### GitHub への通信を止める方法

次のいずれかの操作で github.com への通信が止まります。

- 非公開リポジトリの画像セットを一覧から削除する
- 同じ id の手動 ZIP を読み込んで自動更新を解除する
- Chrome の拡張機能の設定で github.com へのアクセス許可を取り消す

公開リポジトリについても画像セットの削除、同じ id の手動 ZIP の読み込み、Chrome の拡張機能の設定での api.github.com と raw.githubusercontent.com へのアクセス許可の取り消しで通信が止まります。Chrome で GitHub からログアウトしている間も非公開リポジトリは取得できません。どの場合も保存済みのスタンプは残ります（削除した画像セットを除く）。

## 画像セットの作成と配布

手動 ZIP と GitHub リポジトリ（公開・非公開）のどちらでも、設定ファイル stamp-set.json と、そこから相対パスで指定した PNG または WebP 画像を同じ構成で用意します。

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

### GitHub リポジトリでの配布

公開 GitHub リポジトリ（バージョン 2.1.0 以降）や非公開 GitHub リポジトリ（バージョン 2.2.0 以降）に stamp-set.json と画像ファイルを置くだけで配布と自動更新ができます。任意のブランチやサブディレクトリに置く場合も、tree または blob を含む URL を設定画面（options.html）に入力すれば登録できます。スラッシュを含むブランチ名はスラッシュを %2F に URL エンコードして指定してください。

### 手動での ZIP ファイル作成と読み込み

画像ファイルだけを圧縮した ZIP ファイルは読み込めません。stamp-set.json と画像ファイルを 1 つの ZIP ファイルにまとめてください。

- 画像形式は PNG または WebP です。
- 1 枚 5 MB まで、1 セット 1〜200 枚、ZIP 全体 50 MB まで、展開後の合計 200 MB までです。
- 圧縮方式は無圧縮 store または deflate で、パスワードなしで作成します。
- 同じ id の ZIP ファイルを読み込むと画像セットを上書き更新できます。

## バージョンごとの権限と通信・保存データ

権限と通信の詳しい説明は [PRIVACY.md](PRIVACY.md) に記載しています。

### manifest.json の権限

| 項目 | バージョン 2.0.4 | バージョン 2.1.0 | バージョン 2.2.0 |
|---|---|---|---|
| optional_host_permissions | なし | https://api.github.com/* と https://raw.githubusercontent.com/* の 2 件 | https://api.github.com/* と https://raw.githubusercontent.com/* および https://github.com/* の 3 件（https://github.com/* を追加） |
| permissions | storage | storage | storage |
| host_permissions | https://api.typesafe.ai/* と https://api.openai.com/* | 同じ | 同じ |
| content_scripts | https://x.com/* | 同じ | 同じ |
| web_accessible_resources | https://x.com/* | 同じ | 同じ |
| cookies 権限・alarms 権限 | 使わない | 使わない | 使わない |

手動 ZIP のみを使う利用者には GitHub 向けの通信許可を求めません。設定画面（options.html）で GitHub リポジトリを追加または更新するときに Chrome の権限確認ダイアログで api.github.com と raw.githubusercontent.com への許可を求めます。公開 GitHub リポジトリだけを使う利用者には github.com への通信許可を求めません。

### バックグラウンド処理の受付範囲

バックグラウンド処理（src/background.js）は同じ拡張機能 ID からのメッセージを受け付けます。

- https://x.com/ で始まるページから受け付けるメッセージ: 候補選定（judge）、画像取得（images）、スタンプ一覧取得（stamps）、設定画面を開く要求（options）、設定取得（settings）
- 設定画面（options.html）から受け付けるメッセージ: バージョン 2.1.0 以降で addGithubSet、syncGithubSet、syncDueGithubSets（バージョン 2.2.0 の addGithubSet は取得経路 public-api または browser-session を指定可能）

### 公開 GitHub リポジトリとの通信（public-api）

公開 GitHub リポジトリの追加と更新では、次の通信先へのみ HTTPS GET で通信します。どちらの通信も credentials: "omit" で行い、Cookie や認証ヘッダーを送信しません。

- https://api.github.com/repos/<owner>/<repo>/contents/... へ Accept: application/vnd.github+json ヘッダーを付けてアクセスし、リポジトリの内容を確認します。取得元の直下（ルートまたは指定サブディレクトリ）を確認するときに前回の ETag があれば、If-None-Match ヘッダーも送信します。
- https://raw.githubusercontent.com/... へアクセスし、stamp-set.json と新規・変更された画像ファイルのみを取得します。

x.com の入力中の本文、返信先の本文、API キー、その他の利用者データを api.github.com と raw.githubusercontent.com へ送信しません。

### 非公開 GitHub リポジトリとの通信（browser-session）

非公開 GitHub リポジトリの追加と更新では、次の通信を行います。api.github.com は Cookie を受け付けないため使いません。

- https://github.com/<owner>/<repo>/raw/<ブランチ名、または指定が無いときは HEAD>/<パス> に credentials: "include" で HTTPS GET を送ります。Chrome が github.com のログイン Cookie を自動で付けますが、ことぺたは Cookie の値を読まず保存しません。前回の確認で受け取った ETag があれば If-None-Match ヘッダーを送り、変わっていないファイルは受け取りません。
- GitHub はこの要求を raw.githubusercontent.com の token 付きの URL（要求ごとに token が変わる）へ転送し、ことぺたはその応答（stamp-set.json と画像）だけを使います。転送先が raw.githubusercontent.com でない応答（GitHub のログイン画面など）は使いません。
- github.com が「見つからない（404）」と返したときだけ、https://github.com/login に HTTPS GET を 1 回送ります（転送は追わず、応答の本文は読みません）。

要求はことぺたのバックグラウンド処理（Service Worker）から送ります。実機の Chrome で測った送信ヘッダーは Sec-Fetch-Site: none、Sec-Fetch-Mode: cors、Sec-Fetch-Dest: empty で、Origin ヘッダーは付きませんでした。

要求の URL に含まれるのは、利用者が指定したリポジトリの所有者名、リポジトリ名、ブランチ名（指定が無いときは HEAD と、GitHub が返したコミットの SHA）、フォルダ名、stamp-set.json と画像のファイル名だけです。x.com の入力中の本文、返信先の本文、API キー、その他の利用者データを github.com と raw.githubusercontent.com へ送信しません。

### Chrome 内の保存データ

GitHub リポジトリから登録した画像セットについてのみ、Chrome 内の IndexedDB（stampost の sets ストア）に取得元情報として source を保存します。source の項目名はバージョン 2.1.0 とバージョン 2.2.0 で同じで、kind、transport、owner、repo、branch、path、rootEtag、manifestRevision、dirRevisions、fileRevisions、syncState です。

- 公開リポジトリの画像セットでは transport が public-api になります。
- 非公開リポジトリの画像セットでは transport が browser-session になります。rootEtag にはブランチの指定が無いときにだけ GitHub が転送先の URL に入れたコミットの SHA を保存します（ブランチを指定したときは null）。manifestRevision と fileRevisions には raw.githubusercontent.com の ETag を保存します。dirRevisions は空です。

ことぺたは対象の画像セットを削除するまで、または同じ id の手動 ZIP で上書きして source が null になるまで source を保存します。

バージョン 2.0.4 で登録した画像セットの保存データには source プロパティ自体が存在しません。バージョン 2.1.0 以降で手動 ZIP を読み込んだ画像セットでは source が null になります。
