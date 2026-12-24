from flask import Blueprint, render_template, request, redirect, url_for
from models.group import Group
from models.item import Item

item_bp = Blueprint('item', __name__)

@item_bp.route('/group/<int:group_id>')
def group_items(group_id):
    groups = Group.select()
    current_group = Group.get_or_none(Group.id == group_id)
    # TODO: k25061 - current_group に紐づく Item 一覧を取得して渡す
    items = []
    return render_template('group_items.html', groups=groups, current_group=current_group, items=items)

# TODO: k25061 - アイテム追加（POST /item/add）
# TODO: k25061 - アイテム編集（POST /item/<id>/edit）
# TODO: k25061 - アイテム削除（POST /item/<id>/delete）
# TODO: k25061 - グループ追加（POST /group/add）