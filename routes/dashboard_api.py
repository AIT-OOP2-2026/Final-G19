from datetime import date, timedelta

from flask import Blueprint, jsonify

from models.group import Group
from models.item import Item


dashboard_bp = Blueprint('dashboard_api', __name__)

# グループごとに期限が近いアイテムを最大3件取得
@dashboard_bp.route('/api/dashboard-summary')
def dashboard_summary():
    groups = Group.select().order_by(Group.id)

    result = []

    for group in groups:
        items = (
            Item.select()
            .where(
                (Item.group == group) &
                (Item.status == 'active')
            )
            .order_by(Item.expire_date)
            .limit(3)
        )

        item_list = []

        for item in items:
            days_left = (item.expire_date - date.today()).days

            item_list.append({
                'id': item.id,
                'name': item.name,
                'expire_date': item.expire_date.isoformat(),
                'kind': item.kind,
                'days_left': days_left
            })

        result.append({
            'group_id': group.id,
            'group_name': group.name,
            'group_color': group.color,
            'items': item_list
        })

    return jsonify(result)


# 今日から3日以内に期限を迎えるアイテムを取得
@dashboard_bp.route('/api/alerts')
def get_alerts():
    today = date.today()
    limit_date = today + timedelta(days=3)

    items = (
        Item.select()
        .where(
            (Item.status == 'active') &
            (Item.expire_date >= today) &
            (Item.expire_date <= limit_date)
        )
        .order_by(Item.expire_date)
    )

    result = []

    for item in items:
        result.append({
            'id': item.id,
            'name': item.name,
            'group_name': item.group.name,
            'group_color': item.group.color,
            'expire_date': item.expire_date.isoformat(),
            'kind': item.kind,
            'days_left': (item.expire_date - today).days
        })

    return jsonify(result)
