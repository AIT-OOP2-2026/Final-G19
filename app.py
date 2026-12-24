from flask import Flask
from models import init_db
from routes import register_blueprints

app = Flask(__name__)

# DB初期化＆Blueprint登録
init_db()
register_blueprints(app)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)