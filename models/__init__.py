from peewee import SqliteDatabase

db = SqliteDatabase('kigen_calendar.db')

def init_db():
    from models.group import Group
    from models.item import Item
    db.connect(reuse_if_open=True)
    db.create_tables([Group, Item])
        # 前から使っているDBに kind 列がなければ追加する（データは消えない）
    columns = [c.name for c in db.get_columns('item')]
    if 'kind' not in columns:
        db.execute_sql('ALTER TABLE item ADD COLUMN kind VARCHAR(255)')
    # デフォルトグループがなければ自動追加
    for name, color in [('食材', '#ff6b6b'), ('製品', '#4dabf7'), ('予定', '#b197fc')]:
        Group.get_or_create(name=name, defaults={'color': color})