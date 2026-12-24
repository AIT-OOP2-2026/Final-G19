from flask import Blueprint, render_template
from models.group import Group

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def calendar_view():
    groups = Group.select()
    return render_template('calendar.html', groups=groups, active_tab='calendar')

@main_bp.route('/list')
def list_view():
    groups = Group.select()
    return render_template('list.html', groups=groups, active_tab='list')