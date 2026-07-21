from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)


def get_db_connection():
    # Wait a bit for the database to fully start
    time.sleep(2)
    conn = mysql.connector.connect(
        host="db",
        user="root",
        password=os.environ.get("MYSQL_ROOT_PASSWORD"),
        database="myappdb"
    )
    return conn


@app.route('/')
def home():
    return """
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { box-sizing: border-box; }
            body {
                background: linear-gradient(135deg, #43cea2 0%, #185a9d 100%);
                height: 100vh;
                margin: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: 'Segoe UI', sans-serif;
            }
            .card {
                background: rgba(255, 255, 255, 0.97);
                padding: 50px 70px;
                border-radius: 20px;
                box-shadow: 0 15px 40px rgba(0,0,0,0.25);
                text-align: center;
                animation: fadeIn 0.6s ease-in-out;
            }
            .icon {
                font-size: 48px;
                margin-bottom: 10px;
            }
            h1 {
                color: #185a9d;
                margin: 10px 0 5px;
                font-size: 28px;
            }
            p {
                color: #555;
                font-size: 16px;
                margin-bottom: 20px;
            }
            .btn {
                background: #185a9d;
                color: white;
                padding: 10px 24px;
                border-radius: 30px;
                text-decoration: none;
                font-size: 14px;
                transition: 0.3s;
                display: inline-block;
            }
            .btn:hover {
                background: #43cea2;
            }
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(10px); }
                to { opacity: 1; transform: translateY(0); }
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="icon">🐳</div>
            <h1>Flask + MySQL</h1>
            <p>Two containers, working together</p>
            <a class="btn" href="/db-check">Check DB Connection</a>
        </div>
    </body>
    </html>
    """


@app.route('/db-check')
def db_check():
    try:
        conn = get_db_connection()
        conn.close()
        return """
        <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <style>
                body {
                    background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%);
                    height: 100vh;
                    margin: 0;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-family: 'Segoe UI', sans-serif;
                }
                .card {
                    background: white;
                    padding: 40px 60px;
                    border-radius: 20px;
                    box-shadow: 0 15px 40px rgba(0,0,0,0.25);
                    text-align: center;
                }
                h1 { color: #2e7d32; font-size: 26px; }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Database connected successfully!</h1>
            </div>
        </body>
        </html>
        """
    except Exception as e:
        return f"""
        <html>
        <body style="font-family: sans-serif; padding: 40px;">
            <h1 style="color: #c0392b;"> Connection failed</h1>
            <p>{str(e)}</p>
        </body>
        </html>
        """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)