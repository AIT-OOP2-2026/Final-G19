from peewee import Model, AutoField, CharField, DateField, TextField, ForeignKeyField
from models import db
from models.group import Group

class Item(Model):
    id = AutoField()
    group = ForeignKeyField(Group, backref='items', on_delete='CASCADE')
    name = CharField()
    expire_date = DateField()                    # 期限日
    purchased_date = DateField(null=True)        # 購入日（任意）
    memo = TextField(null=True)                  # 保管場所・メモ（任意）
    kind = CharField(null=True)                  # 期限の種類（食材だけ：消費期限 / 賞味期限）
    status = CharField(default='active')         # active / consumed

    class Meta:
        database = db