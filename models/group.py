from peewee import Model, AutoField, CharField
from models import db

class Group(Model):
    id = AutoField()
    name = CharField(unique=True)   # 食材, 製品, 予定, 課題, 病院...
    color = CharField(default='#4dabf7')  # カレンダー表示色

    class Meta:
        database = db