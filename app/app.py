from flask import Flask
import MySQLdb
import os

app = Flask(__name__)

@app.route('/')
def index():
    try:
        db = MySQLdb.connect(
            host=os.environ.get('MYSQL_HOST', 'db'),
            user=os.environ.get('MYSQL_USER', 'root'),
            passwd=os.environ.get('MYSQL_PASSWORD', 'root'),
            db=os.environ.get('MYSQL_DB', 'Myapp_base')
        )
        return "<h1>✅ Conectat la MySQL (Myapp_base)!</h1>"
    except Exception as e:
        return f"<h1>❌ Eroare: {e}</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)