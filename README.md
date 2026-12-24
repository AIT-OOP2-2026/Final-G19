# アプリ名: キゲン・カレンダー（Final-G19）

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

## 概要
食材の賞味・消費期限や、日用品・製品の使用期限、課題や病院などの予定を**グループごとに整理し、カレンダーと一覧で一括管理できるWebアプリケーション**です。
デフォルトの「食材」「製品」「予定」に加え、ユーザーが自由にグループを追加でき、右上のボタンで月間カレンダー表示（画面A）とグループ別の直近3件一覧表示（画面B）を切り替えられます。

## 登録データ構成
- **グループ（Group）**: ID, グループ名（食材・製品・予定・課題など）, カレンダー表示色
- **アイテム（Item）**: ID, グループID, 名前, 期限日, 購入日（任意）, 保管場所・メモ（任意）, ステータス（管理中 / 消費済み）

## アピールポイント

<!-- 完成後にデモ動画やスクリーンショットをここに貼り付け -->

## 動作条件: require

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3

## 使い方: usage

app.pyを実行し、ブラウザで "http://127.0.0.1:8080" にアクセスしてください。

```bash
$ python app.py
# Try accessing "http://127.0.0.1:8080" in your browser.
```
