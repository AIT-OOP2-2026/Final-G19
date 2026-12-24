from flask import Blueprint, jsonify

dashboard_bp = Blueprint('dashboard_api', __name__)

@dashboard_bp.route('/api/dashboard-summary')
def dashboard_summary():
    # TODO: k25141 - グループごとに期限が近い上位3件を返す処理を実装
    return jsonify([])

@dashboard_bp.route('/api/alerts')
def get_alerts():
    # TODO: k25141 - 今日から3日以内の期限間近アイテムを返す処理を実装
    return jsonify([])