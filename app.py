import os
from flask import Flask, render_template
from api.routes import api_bp
from database.init_db import init_db

def create_app():
    app = Flask(__name__)

    # Register API blueprint
    app.register_blueprint(api_bp)

    # Root route - loads minimal starter page
    @app.route('/')
    def index():
        return render_template('index.html')

    return app

app = create_app()

if __name__ == '__main__':
    # Initialize DB with seed data if not already present
    init_db()
    print("Starting Flask development server...")
    print("Dashboard: http://127.0.0.1:5000/")
    print("API JSON:   http://127.0.0.1:5000/api/sales")
    app.run(debug=True, host='127.0.0.1', port=5000)
