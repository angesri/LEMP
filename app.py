from flask import Flask
import mysql.connector
app = Flask(__name__)
@app.route('/')
def home():
# Connect to MySQL/MariaDB
    conn = mysql.connector.connect(
        host="localhost",
        user="riku",
        password="kahdeksan",
        database="exampledb"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT NOW()")
    db_time = cursor.fetchone()[0]
    cursor.execute("SELECT 'Hello from MySQL!'")
    result = cursor.fetchone()
# Clean up
    cursor.close()
    conn.close()
    return f"""
    <html>
    <head>
        <title>Flask + MySQL</title>
        <style>
            body {{
                background-color: #d9f0ff;
                color: #333;
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 20%;
            }}
            h1 {{
                font-size: 2em;
            }}
            p {{
                font-size: 1.2em;
            }}
        </style>
    </head>
    <body>
        <h1>{result[0]}</h1>
        <p>Database time: {db_time}</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
