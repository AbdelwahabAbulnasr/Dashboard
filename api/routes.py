from flask import Blueprint, jsonify
from database.db import get_db_connection

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/sales', methods=['GET'])
def get_sales():
    """Returns monthly sales data from SQLite."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, month, category, revenue, expenses, profit, units_sold
        FROM monthly_sales
        ORDER BY month ASC, category ASC
    """)
    rows = cursor.fetchall()
    conn.close()

    data = [dict(row) for row in rows]
    return jsonify({
        "status": "success",
        "count": len(data),
        "data": data
    })
