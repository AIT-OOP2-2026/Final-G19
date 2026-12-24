from flask import Blueprint, jsonify, request

calendar_bp = Blueprint('calendar_api', __name__)

@calendar_bp.route('/api/calendar-events')
def calendar_events():
    group_id = request.args.get('group_id')
    # TODO: k25142 - FullCalendar用のJSON形式でイベントを返す（group_id指定時は絞り込み）
    return jsonify([
        {"title": "【サンプル】チョコレート", "start": "2026-12-24", "color": "#ff6b6b"}
    ])