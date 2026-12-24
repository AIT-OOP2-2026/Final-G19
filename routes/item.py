from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, abort
from models.group import Group
from models.item import Item

item_bp = Blueprint('item', __name__)


FOOD_GROUP_NAME = '食材'
FOOD_KINDS = ['消費期限', '賞味期限']


def get_kind(group_id):
    """食材グループのときだけ、フォームの「期限の種類」を使う。それ以外は None"""
    group = Group.get_or_none(Group.id == group_id)
    kind = request.form.get('kind')
    if group and group.name == FOOD_GROUP_NAME and kind in FOOD_KINDS:
        return kind
    return None


def to_date(text):
    """フォームの日付（'2026-12-24' の形）を date に変える。空なら None"""
    if not text:
        return None
    return date.fromisoformat(text)


# アイテム一覧（左）＋ 追加・編集フォーム（右）
@item_bp.route('/group/<int:group_id>')
def group_items(group_id):
    groups = Group.select()
    current_group = Group.get_or_none(Group.id == group_id)
    if current_group is None:
        abort(404)

    # このグループの、まだ使っていない（active）アイテムを期限が近い順に取る
    query = (Item.select()
             .where((Item.group == current_group) & (Item.status == 'active'))
             .order_by(Item.expire_date))

    # 検索（?q=チョコ のように名前で絞り込む）
    q = request.args.get('q', '').strip()
    if q:
        query = query.where(Item.name.contains(q))
    items = list(query)

    # 編集ボタンを押したとき（?edit=3）は、そのアイテムをフォームに入れておく
    edit_item = None
    edit_id = request.args.get('edit', type=int)
    if edit_id:
        edit_item = Item.get_or_none(Item.id == edit_id)

    return render_template('group_items.html',
                           groups=groups,
                           current_group=current_group,
                           items=items,
                           edit_item=edit_item,
                           q=q,
                           food_kinds=FOOD_KINDS,
                           food_group_name=FOOD_GROUP_NAME,
                           today=date.today())


# アイテム追加
@item_bp.route('/item/add', methods=['POST'])
def item_add():
    group_id = int(request.form['group_id'])
    group = Group.get_or_none(Group.id == group_id)

    # どのアイテムにも共通の項目
    common = dict(
        group=group_id,
        name=request.form['name'],
        purchased_date=to_date(request.form.get('purchased_date')),
        memo=request.form.get('memo') or None,
    )

    if group and group.name == FOOD_GROUP_NAME:
        # 食材：消費期限と賞味期限を一度に入れられる
        # 入力されたほうだけ、それぞれ1件ずつ保存する（カレンダーで色を分けるため）
        dates = [('消費期限', request.form.get('expire_date_shohi')),
                 ('賞味期限', request.form.get('expire_date_shomi'))]
        for kind, text in dates:
            if text:
                Item.create(expire_date=to_date(text), kind=kind, **common)
    else:
        # 食材以外：期限日は1つ
        Item.create(expire_date=to_date(request.form['expire_date']), kind=None, **common)

    return redirect(url_for('item.group_items', group_id=group_id))


# アイテム編集
@item_bp.route('/item/<int:item_id>/edit', methods=['POST'])
def item_edit(item_id):
    item = Item.get_or_none(Item.id == item_id)
    if item is None:
        abort(404)
    item.group = int(request.form['group_id'])
    item.name = request.form['name']
    item.expire_date = to_date(request.form['expire_date'])
    item.purchased_date = to_date(request.form.get('purchased_date'))
    item.memo = request.form.get('memo') or None
    item.kind = get_kind(item.group_id)
    item.save()
    return redirect(url_for('item.group_items', group_id=item.group_id))


# アイテム削除
@item_bp.route('/item/<int:item_id>/delete', methods=['POST'])
def item_delete(item_id):
    item = Item.get_or_none(Item.id == item_id)
    if item is None:
        abort(404)
    group_id = item.group_id
    item.delete_instance()
    return redirect(url_for('item.group_items', group_id=group_id))


# 消費済みにする（消さずに status を consumed に変えて、一覧から外す）
@item_bp.route('/item/<int:item_id>/consume', methods=['POST'])
def item_consume(item_id):
    item = Item.get_or_none(Item.id == item_id)
    if item is None:
        abort(404)
    item.status = 'consumed'
    item.save()
    return redirect(url_for('item.group_items', group_id=item.group_id))


# グループ追加
@item_bp.route('/group/add', methods=['POST'])
def group_add():
    name = request.form['name'].strip()
    color = request.form.get('color') or '#4dabf7'
    group, created = Group.get_or_create(name=name, defaults={'color': color})
    return redirect(url_for('item.group_items', group_id=group.id))
