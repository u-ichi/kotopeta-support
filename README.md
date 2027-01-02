# ことぺた サポート・利用者案内

「ことぺた」は x.com の投稿・返信・引用に、自分で用意したスタンプ画像を本文に合わせて選んで添付する Chrome 拡張機能です。投稿ボタンや返信ボタンを自動で押すことはありません。DM は対象外です。

「ことぺた」は X Corp. が提供・承認・後援するものではありません。

- 提供者: u1
- プライバシーポリシー: [PRIVACY.md](PRIVACY.md)
- お問い合わせ先: developer@u-kt.com

## 対象バージョン

| バージョン | 公開状況 | 対応する画像セットの登録方式 |
|---|---|---|
| バージョン 2.0.4 | Chrome ウェブストアで公開中 | 手動 ZIP のみ |
| バージョン 2.1.0 | Chrome ウェブストア未公開（配布 ZIP を手動インストール） | 手動 ZIP、公開 GitHub リポジトリからの自動更新（取得経路 public-api） |
| バージョン 2.2.0 | Chrome ウェブストア未公開（審査中に取り下げ、内容をバージョン 2.3.0 に含めた） | 手動 ZIP、公開 GitHub リポジトリからの自動更新（public-api）、非公開 GitHub リポジトリからの自動更新（取得経路 browser-session） |
| バージョン 2.3.0 | Chrome ウェブストアで審査中 | バージョン 2.2.0 と同じ（手動 ZIP、公開 GitHub リポジトリからの自動更新、非公開 GitHub リポジトリからの自動更新。設定画面の「画像セット」欄の案内、追加後の結果の文、アイコンを更新） |

## 使い始めの手順

インストール直後のことぺたにはスタンプ画像は入っていません。次の順に設定してください。

1. ことぺたの設定画面（options.html）を開きます。
2. 冒頭の「スタンプ候補のための本文の利用」で用途と送信先を確認し、「上記の本文の利用と送信に同意する」にチェックを入れて「同意を保存」を押します。
3. 「画像セット」欄で画像セットを追加します。バージョン 2.0.4 では自分の画像セットの ZIP ファイルを手動で読み込む方式（手動 ZIP）を使います。バージョン 2.1.0 では手動 ZIP と公開 GitHub リポジトリの登録を使えます。バージョン 2.2.0 以降ではそれらに加えて非公開 GitHub リポジトリの登録を使えます。バージョン 2.3.0 では「画像セット」欄の「AI で画像セットを作る」の手順を使って画像セットを用意でき、「ZIP で追加」または「GitHub から追加」の欄から追加します。ZIP ファイルはドラッグ＆ドロップでも追加できます。一覧に追加されたことを確認します。
4. x.com を開くか再読み込みし、投稿・返信・引用の入力欄に本文を入力すると候補が最大 5 枚並びます。

API キーを設定しなくても、Chrome 内だけで動く「キーワード照合」で候補表示と添付を利用できます。

## GitHub リポジトリからの登録と自動更新

バージョン 2.0.4 までは手動 ZIP だけに対応していました。バージョン 2.1.0 では手動 ZIP を残したまま、公開 GitHub リポジトリからの自動更新をトークン登録と GitHub ログインなしで利用できるようにしました。バージョン 2.2.0 ではさらに、非公開 GitHub リポジトリもトークン登録なしで、その Chrome の GitHub のログイン状態を使って自動更新できるようにしました。バージョン 2.3.0 の機能、権限、送るデータ、保存するデータはバージョン 2.2.0 と同じです。

公開リポジトリは今までどおり public-api で取得します。公開リポジトリとして見つからなかったリポジトリだけを、利用者が「非公開リポジトリとして追加」を押したときに browser-session で取得します。Chrome ウェブストアではバージョン 2.0.4 を公開中で、バージョン 2.3.0 は審査中です。バージョン 2.1.0 はストアに出しておらず、配布 ZIP を手動でインストールして使います。バージョン 2.2.0 は審査中に取り下げてストアでは公開せず、その内容をバージョン 2.3.0 に含めました。バージョン 2.1.0 を利用中に非公開リポジトリのスタンプを使いたい場合は手動 ZIP を読み込んでください。

バージョン 2.3.0 の設定画面（options.html）の「画像セット」欄には次の案内を表示しています。

- 「画像セット」欄の冒頭には「Codex で作った画像や手持ちの画像をスタンプにできます。追加した画像はこの Chrome の中に保存します。」と表示しています。
- 「GitHub から追加」の入力欄「リポジトリ」の下には「見本: https://github.com/u-ichi/kotopeta-support/tree/main/sample を入れると、見本の画像セットで試せます。」と表示しています。
- 「GitHub から追加」の手順 3 には「初めて追加するときは、公開リポジトリでも Chrome の確認画面が出ます。非公開リポジトリは、この Chrome で GitHub にログインしていれば追加できます。そのときの github.com への許可は、ログイン中の GitHub アカウントが読めるすべてのリポジトリに及びますが、ことぺたが読むのは指定したリポジトリの stamp-set.json と画像だけです。」と表示しています。

バージョン 2.1.0 とバージョン 2.2.0 の設定画面（options.html）の「画像セット」欄には次の案内を表示しています。

- 「GitHub リポジトリまたは zip から画像セットを追加できます。画像はこの Chrome の中だけに保存し、判定のときも外へ送りません。」
- 「GitHub から追加するときは初回のみ Chrome が api.github.com と raw.githubusercontent.com への通信許可を求めます（画像セットの取得にのみ使用します）。」
- 「非公開リポジトリは、この Chrome で GitHub にログインしていれば追加できます。公開リポジトリとして見つからなかったときに出る「非公開リポジトリとして追加」を押すと、Chrome が github.com への通信許可も求めます。この許可はログイン中の GitHub アカウントが読めるすべてのリポジトリに及びますが、ことぺたが読むのは指定したリポジトリの stamp-set.json と画像だけです。」

### 指定できるリポジトリの形式

入力欄「リポジトリ」（バージョン 2.1.0 とバージョン 2.2.0 では「GitHub リポジトリから自動更新」）に指定できる形式は公開リポジトリと非公開リポジトリで共通です。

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
2. 入力欄「リポジトリ」（バージョン 2.1.0 とバージョン 2.2.0 では「GitHub リポジトリから自動更新」）に公開 GitHub リポジトリを入力します。
3. 「GitHub から追加」を押します。
4. 初回の追加または更新時のみ Chrome の権限確認ダイアログが開きます。https://api.github.com/* と https://raw.githubusercontent.com/* へのアクセスを許可してください。

### 非公開 GitHub リポジトリの登録手順（バージョン 2.2.0 以降）

非公開リポジトリを追加する前に、Chrome の通信許可の範囲を確認してください。「非公開リポジトリとして追加」を押すと、Chrome が https://github.com/* への通信許可を求めます。この許可はログイン中の GitHub アカウントが読めるすべてのリポジトリに及びますが、ことぺたが読むのは指定したリポジトリの stamp-set.json と画像だけです。許可しなければ github.com へ通信しません。

ことぺたは cookies 権限を持たず、Cookie の値を読まず、保存もしません。トークンも使わず、保存もしません。

追加する Chrome で GitHub にログインした状態で、次の手順で追加してください。

1. 設定画面（options.html）の入力欄「リポジトリ」（バージョン 2.2.0 では「GitHub リポジトリから自動更新」）にリポジトリを入力し、「GitHub から追加」を押します。初回のみ Chrome が api.github.com と raw.githubusercontent.com への通信許可を求めます。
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

### AI で画像セットを作る（make_stamp_set.py）

[tools/make_stamp_set.py](tools/make_stamp_set.py) は、キャラクターの説明から「おはよう」「ありがとう」など 20 枚のスタンプ画像を Codex CLI で作成し、<名前>.zip と <名前> フォルダ（stamp-set.json と images フォルダ）を作るスクリプトです。画像は PNG（images/<id>.png）になります。

必要な環境は Python 3.9 以上と、ChatGPT のアカウントでログインした Codex CLI（https://github.com/openai/codex ）です。ほかの Python パッケージをインストールする必要はありません。OpenAI の API キーは要りません。画像は ChatGPT のプランの範囲で作ります。

1. GitHub の tools/make_stamp_set.py の画面で「Download raw file」を押して保存します。
2. Mac はターミナル、Windows は PowerShell を開き、次の 2 行を実行します（Windows では python3 の代わりに py を使います）。

   ```sh
   cd ~/Downloads
   python3 make_stamp_set.py
   ```

3. 「キャラクターの説明」にたとえば「白と茶色のぶち猫」と入力し、「画像セットの名前」にたとえば「うちの猫」と入力します。名前を空欄にすると「マイスタンプ」になります。「20 枚を Codex で作ります。作り始めますか？ [y/N]」に y を入力して Enter を押すと、Codex が同時に 3 枚まで画像を作り、[1/20] のように進みます。同時実行数は --jobs で変えられます。
4. 「うちの猫.zip を作りました」と表示されたら完了です。ことぺたの設定画面の「画像セット（.zip）を選ぶ」で うちの猫.zip を読み込むか、うちの猫 フォルダの中身（stamp-set.json と images フォルダ）を GitHub リポジトリに置いて登録します。GitHub からの登録手順はこの README の「GitHub リポジトリからの登録と自動更新」を確認してください。

#### スタンプを足す

作った後に枚数を増やすときや、候補に出したい言葉（keywords）や使う場面（use）を決めて足すときは、足したいスタンプを文で書いて add を実行します。

```sh
python3 make_stamp_set.py add うちの猫.json "会議や仕事の連絡で使うスタンプ" --count 10
python3 make_stamp_set.py add うちの猫.json "「締め切り」「残業」と書いたときに出るスタンプ" --count 2
```

Codex がスタンプごとに id、セリフ（label）、ポーズ（pose）、使う場面（use）、候補に出す言葉（keywords）、分類（group）を考え、端末にセリフの一覧を表示します。id とセリフ（label）は既にあるスタンプや同時に足すスタンプと重なりません。

一覧を確認して y を入力すると、うちの猫.json の stamps の末尾に足して保存し、足した分の画像だけを作り、うちの猫.zip と うちの猫 フォルダを作り直します。y 以外を入力すると、うちの猫.json を変えずに中止します。

--yes を付けると確認を省けます。--count の既定は 10 です。合計が 200 枚を超えるときは止まります。

画像を作れなかったときは、add を繰り返さず `python3 make_stamp_set.py generate うちの猫.json` で続きから作ります。add を繰り返すと新しいスタンプをまた足してしまいます。

2 つ目の例を実物の Codex で実行したときは、「締め切り待って〜！」と「ただいま残業中…」が足され、keywords には「締め切り」「〆切」「納期」「残業」「定時を過ぎた」などが入りました。

できた うちの猫.zip をことぺたの設定画面の「画像セット（.zip）を選ぶ」で読み込み直すか、うちの猫 フォルダの中身を GitHub に置き直すと反映されます。GitHub から追加した画像セットは自動で取り込まれます。

手でスタンプを足すときや内容を直すときは、うちの猫.json の stamps を直してから `python3 make_stamp_set.py generate うちの猫.json` を実行します。stamps の項目は次のとおりです。

| 項目 | 内容 |
|---|---|
| id | 半角の英小文字か数字で始まり、半角の英小文字・数字・ハイフン・アンダースコアで 40 文字まで。既にあるスタンプや同時に足すスタンプと重複させない |
| label | セリフ。40 文字まで。draw_label が true（既定）のとき画像の下に描かれる。既にあるスタンプや同時に足すスタンプと重複させない |
| pose | 描くポーズと表情 |
| use | どんな本文に合うかの説明。200 文字まで |
| keywords | 本文に入っていたら候補にする言葉。30 個まで、各 40 文字まで |
| group | 分類（スタンプ一覧の見出し）。40 文字まで |

generate はまだ画像がないスタンプだけを作るため、足した分の画像だけを作成します。keywords や use、group だけを直したときも generate を実行すると、うちの猫.zip と うちの猫 フォルダが作り直されます。すでにある画像を描き直すときは、`python3 make_stamp_set.py generate うちの猫.json --redo ohayo` のように --redo に id を指定してください。

補足は次のとおりです。

- 1 行で実行するときは `python3 make_stamp_set.py make "白と茶色のぶち猫" --name うちの猫` を実行します。最初に 1 枚だけ試すときは `python3 make_stamp_set.py make "白と茶色のぶち猫" --name うちの猫 --limit 1` のように --limit 1 を付けます。残りを作るときは --limit 1 を外して同じコマンドを実行します。
- 1 枚ずつ作るときは --jobs 1 を付けます。Codex を起動せずに指示文だけを表示するときは --dry-run を付けます。
- 途中で止まったときは、同じコマンドをもう一度実行します。できている画像は作り直さず、続きから作成します。Codex がエラーで終了したスタンプや PNG が見つからなかったスタンプは飛ばして次の画像を作り、最後に作れなかったスタンプの id を表示します。続きから作るときは --limit と --redo を付けずに実行してください。
- 気に入らない画像があるときは、`python3 make_stamp_set.py generate うちの猫.json --redo ohayo` のように --redo に stamps の id を指定して作り直します。前の画像は <名前>.old フォルダ（たとえば うちの猫.old）に残ります。
- 絵柄（style）を変えるときは、うちの猫.json の style を書き換えてから `python3 make_stamp_set.py generate うちの猫.json` を実行します。同じキャラクターにそろえたいときは、make では --reference に参照画像のパスを指定します。generate を使うときは うちの猫.json の reference に参照画像のパスを書いてください。すでにある画像に新しい絵柄や参照画像を反映するときは --redo に id を指定してください。
- 別の画像セットを作るときは別の名前を入力します。同じ名前のまま別のキャラクターの説明を入れると、うちの猫.json の character と食い違うためスクリプトは止まります。
- 同じ名前で作り直した ZIP ファイルを読み込むと、ことぺたの画像セットが置き換わります（画像セットの id は名前から決まります）。
- 手持ちの PNG または WebP 画像で作るときは、`python3 make_stamp_set.py pack 画像のフォルダ --name うちの猫` を実行します。pack は Python だけで動きます。画像のファイル名がセリフになり、先頭の「01_」のような番号は取り除きます。

### 見本の画像セット（sample フォルダ）

sample フォルダには make_stamp_set.py と同じ指示文で Codex（GPT Image）が作成した猫のスタンプ画像 6 枚（おはよう、ありがとう、いいね！、おやすみ、りょうかい、おつかれさま）と stamp-set.json があります。

バージョン 2.1.0 以降のことぺたでは、設定画面の入力欄「リポジトリ」（バージョン 2.1.0 とバージョン 2.2.0 では「GitHub リポジトリから自動更新」）に https://github.com/u-ichi/kotopeta-support/tree/main/sample を入力して「GitHub から追加」を押すと、見本の画像セット「見本の猫」で登録の流れを試せます。

自分の GitHub リポジトリに画像セットを置くときは、sample フォルダまたは make_stamp_set.py が作成した <名前> フォルダと同じ並びにしてください。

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

tools/make_stamp_set.py の make と pack は、下の条件に合う ZIP ファイルを作成します（pack は画像 1 枚あたり 5 MB の上限を確認しません）。

画像ファイルだけを圧縮した ZIP ファイルは読み込めません。stamp-set.json と画像ファイルを 1 つの ZIP ファイルにまとめてください。

- 画像形式は PNG または WebP です。
- 1 枚 5 MB まで、1 セット 1〜200 枚、ZIP 全体 50 MB まで、展開後の合計 200 MB までです。
- 圧縮方式は無圧縮 store または deflate で、パスワードなしで作成します。
- 同じ id の ZIP ファイルを読み込むと画像セットを上書き更新できます。

## バージョンごとの権限と通信・保存データ

権限と通信の詳しい説明は [PRIVACY.md](PRIVACY.md) に記載しています。

### manifest.json の権限

| 項目 | バージョン 2.0.4 | バージョン 2.1.0 | バージョン 2.2.0 | バージョン 2.3.0 |
|---|---|---|---|---|
| optional_host_permissions | なし | https://api.github.com/* と https://raw.githubusercontent.com/* の 2 件 | https://api.github.com/* と https://raw.githubusercontent.com/* および https://github.com/* の 3 件（https://github.com/* を追加） | 同じ |
| permissions | storage | storage | storage | storage |
| host_permissions | https://api.typesafe.ai/* と https://api.openai.com/* | 同じ | 同じ | 同じ |
| content_scripts | https://x.com/* | 同じ | 同じ | 同じ |
| web_accessible_resources | https://x.com/* | 同じ | 同じ | 同じ |
| cookies 権限・alarms 権限 | 使わない | 使わない | 使わない | 使わない |

手動 ZIP のみを使う利用者には GitHub 向けの通信許可を求めません。設定画面（options.html）で GitHub リポジトリを追加または更新するときに Chrome の権限確認ダイアログで api.github.com と raw.githubusercontent.com への許可を求めます。公開 GitHub リポジトリだけを使う利用者には github.com への通信許可を求めません。

### バックグラウンド処理の受付範囲

バックグラウンド処理（src/background.js）は同じ拡張機能 ID からのメッセージを受け付けます。

- https://x.com/ で始まるページから受け付けるメッセージ: 候補選定（judge）、画像取得（images）、スタンプ一覧取得（stamps）、設定画面を開く要求（options）、設定取得（settings）
- 設定画面（options.html）から受け付けるメッセージ: バージョン 2.1.0 以降で addGithubSet、syncGithubSet、syncDueGithubSets（バージョン 2.2.0 以降の addGithubSet は取得経路 public-api または browser-session を指定可能）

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

GitHub リポジトリから登録した画像セットについてのみ、Chrome 内の IndexedDB（stampost の sets ストア）に取得元情報として source を保存します。source の項目名はバージョン 2.1.0、2.2.0、2.3.0 で同じで、kind、transport、owner、repo、branch、path、rootEtag、manifestRevision、dirRevisions、fileRevisions、syncState です。

- 公開リポジトリの画像セットでは transport が public-api になります。
- 非公開リポジトリの画像セットでは transport が browser-session になります。rootEtag にはブランチの指定が無いときにだけ GitHub が転送先の URL に入れたコミットの SHA を保存します（ブランチを指定したときは null）。manifestRevision と fileRevisions には raw.githubusercontent.com の ETag を保存します。dirRevisions は空です。

ことぺたは対象の画像セットを削除するまで、または同じ id の手動 ZIP で上書きして source が null になるまで source を保存します。

バージョン 2.0.4 で登録した画像セットの保存データには source プロパティ自体が存在しません。バージョン 2.1.0 以降で手動 ZIP を読み込んだ画像セットでは source が null になります。
