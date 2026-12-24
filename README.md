# アプリ名: キゲン・カレンダー（Final-G19）

食材の賞味・消費期限や、日用品・製品の使用期限、課題や病院などの予定を**グループごとに整理し、カレンダーと一覧で一括管理できるWebアプリケーション**です。  
デフォルトの「食材」「製品」「予定」に加え、ユーザーが自由にグループを追加でき、右上のボタンで**月間カレンダー表示（画面A）**と**グループ別の直近3件一覧表示（画面B）**を切り替えられます。

---

## メンバー・役割分担

| 役割 | GitHub ID | 担当機能（データ） | 主な担当ファイル |
| :--- | :--- | :--- | :--- |
| リーダー | yumenon-alt | 全体設計・トップ画面土台・統合・PR管理 | `app.py`, `templates/base.html`, `static/css/style.css`, `README.md` |
| メンバー | almondchocola10-svg | アイテム・グループの登録・編集・削除（CRUD） | `models/item.py`, `routes/item.py`, `templates/group_items.html` |
| メンバー | HikaYoko141 | 期限間近アラート、要素追加時の画面B（一覧画面）反映 | `routes/dashboard_api.py`, `static/js/dashboard.js` |
| メンバー | 142Hikaru | カレンダー表示・API実装・グループ絞り込み | `routes/calendar_api.py`, `static/js/calendar.js` |

### 開発ルール（全員共通）
- 作業前に `main` ブランチを最新化（Fetch / Pull）してから、自分用の作業ブランチ（例：`feature/item`）を作成して実装する。
- Pull Request を作成する際は、マージ先が必ず自分たちのグループリポジトリの `main` になっていることを確認する。

---

## 主な機能

- **画面A（カレンダー表示）**: 月間カレンダー上に期限日をグループごとの色で表示し、左タブやAPI経由で絞り込みが可能。
- **画面B（一覧表示）**: グループごとの枠に直近の期限・予定を最大3件ずつ表示し、期限間近アラートを確認可能。
- **グループ別アイテム管理（CRUD）**:
  - 期限が近い順に一覧表示（3日以内は赤、7日以内はオレンジで色分けし「あと◯日」を表示）
  - アイテムの追加・編集・削除（削除時は確認メッセージを表示）
  - 「消費済み」ボタン（データを削除せず `status` を `consumed` に変更し、一覧から非表示化）
  - アイテム名での検索機能
- **カスタムグループ追加**: 「食材」「製品」「予定」のデフォルトに加え、課題・病院などのグループを自由に追加可能。

---

## ディレクトリ構成

コンフリクトを防ぐため、Flask の Blueprint を用いて担当ごとにファイルを分割しています。

```text
Final-G19/
├── app.py                   # アプリ起動・DB初期化・Blueprint登録
├── seed.py                  # 動作確認用ダミーデータ投入スクリプト
├── kigen_calendar.db        # SQLiteデータベース（起動時に自動生成）
├── README.md                # 本ドキュメント
├── models/
│   ├── __init__.py          # DB接続・テーブル作成・初期グループ投入
│   ├── group.py             # Groupモデル（グループ名・表示色）
│   └── item.py              # Itemモデル（アイテム名・期限日・状態など）
├── routes/
│   ├── __init__.py          # Blueprint一括登録
│   ├── main.py              # 画面A（カレンダー）・画面B（一覧）のルート
│   ├── item.py              # グループ別アイテム一覧・CRUD・グループ追加
│   ├── dashboard_api.py     # 画面Bの直近3件・期限間近アラート用API
│   └── calendar_api.py      # カレンダー表示・グループ絞り込み用API
├── static/
│   ├── css/
│   │   └── style.css        # 共通レイアウト・左タブ・切替ボタンのスタイル
│   └── js/
│       ├── dashboard.js     # 画面B（直近3件カード・アラート）の描画処理
│       └── calendar.js      # 画面A（カレンダー）の描画・絞り込み処理
└── templates/
    ├── base.html            # 共通枠（ヘッダー・左のグループタブ・右上切替ボタン）
    ├── calendar.html        # 画面A（月間カレンダー）
    ├── list.html            # 画面B（グループ別直近3件一覧・アラート）
    └── group_items.html     # グループタブ選択時の一覧・追加・編集・削除・検索画面
```

---

## データベース設計（SQLite / Peewee）

### 1. `Group` テーブル（`models/group.py`）
| カラム名 | 型 | 制約 / デフォルト | 説明 |
| :--- | :--- | :--- | :--- |
| `id` | AutoField | 主キー | グループID |
| `name` | CharField | `unique=True` | グループ名（食材, 製品, 予定, 課題, 病院など） |
| `color` | CharField | `'#4dabf7'` | カレンダー上のイベント表示色 |

### 2. `Item` テーブル（`models/item.py`）
| カラム名 | 型 | 制約 / デフォルト | 説明 |
| :--- | :--- | :--- | :--- |
| `id` | AutoField | 主キー | アイテムID |
| `group` | ForeignKeyField | `Group` (`CASCADE`) | 所属グループの外部キー |
| `name` | CharField | 必須 | アイテム名・予定名 |
| `expire_date` | DateField | 必須 | 期限日 |
| `purchased_date` | DateField | `null=True` | 購入日（任意） |
| `memo` | TextField | `null=True` | 保管場所・メモ（任意） |
| `status` | CharField | `'active'` | 状態（`active`: 管理中 / `consumed`: 消費済み） |

### リレーション
- **`Group` (1) : `Item` (多)** — 1つのグループに複数のアイテムが紐づきます（`on_delete='CASCADE'`）。

---

## 主なファイルと使用している関数

### 初期化・起動周り
| ファイル | 関数名 | 説明 |
| :--- | :--- | :--- |
| `models/__init__.py` | `init_db()` | SQLite データベースへの接続、`Group` / `Item` テーブルの作成、およびデフォルトグループ（食材・製品・予定）の初期登録を行う。 |
| `routes/__init__.py` | `register_blueprints(app)` | `main_bp`, `item_bp`, `dashboard_bp`, `calendar_bp` の各 Blueprint を Flask アプリに登録する。 |
| `app.py` | `app.run(...)` | `init_db()` と `register_blueprints(app)` を呼び出し、`0.0.0.0:8080`（デバッグモード有効）でサーバーを起動する。 |
| `seed.py` | *(スクリプト)* | 動作確認用のサンプルデータ（チョコレート、牛乳、歯ブラシの替え刃、歯科検診）を重複しないよう `get_or_create` で登録する。 |

### ルーティング・API関数
| ファイル | URL / メソッド | 関数名 | 説明 |
| :--- | :--- | :--- | :--- |
| `routes/main.py` | `GET /` | `calendar_view()` | 全グループを取得し、画面A（`calendar.html`）を表示する。 |
| `routes/main.py` | `GET /list` | `list_view()` | 全グループを取得し、画面B（`list.html`）を表示する。 |
| `routes/item.py` | `GET /group/<int:group_id>` | `group_items(group_id)` | 指定グループに紐づくアイテムを期限が近い順に表示する（検索・色分け・「あと◯日」表示に対応）。 |
| `routes/item.py` | `POST /item/add` | *(実装)* | 新しいアイテムをデータベースに追加する。 |
| `routes/item.py` | `POST /item/<int:item_id>/edit` | *(実装)* | 既存アイテムの内容を更新する。 |
| `routes/item.py` | `POST /item/<int:item_id>/delete` | *(実装)* | 確認ダイアログを経てアイテムを削除する。 |
| `routes/item.py` | `POST /group/add` | *(実装)* | ユーザーが新しいカスタムグループを追加する。 |
| `routes/dashboard_api.py` | `GET /api/dashboard-summary` | `dashboard_summary()` | グループごとに期限が近い上位3件をJSON形式で返す。 |
| `routes/dashboard_api.py` | `GET /api/alerts` | `get_alerts()` | 今日から3日以内の期限間近アイテムをJSON形式で返す。 |
| `routes/calendar_api.py` | `GET /api/calendar-events` | `calendar_events()` | カレンダー表示用のイベント一覧をJSON形式で返す（`?group_id=` 指定時は絞り込み）。 |

---

## アピールポイント

<!-- 完成後にデモ動画やスクリーンショットをここに貼り付け -->

---

## 動作条件: require

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

---

## 使い方: usage
app.pyを実行し、ブラウザで "http://127.0.0.1:8080" にアクセスしてください。

```bash
$ python seed.py   # 初回のみ（ダミーデータを入れたい場合）
$ python app.py
# Try accessing "http://127.0.0.1:8080" in your browser.
```