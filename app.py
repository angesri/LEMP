from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
        <head>
            <title>LEMP Tehtava</title>
            <style>
                body {
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    background-color: #f0f0f0;
                    font-family: Arial, sans-serif;
                }
                h1 {
                    font-size: 3em;
                    margin-bottom: 1em;
                }
                .time-box {
                    background-color: #ffffff;
                    border: 2px solid #ccc;
                    padding: 20px;
                    border-radius: 10px;
                    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
                    font-size: 1.5em;
                    color: #333;
                }
            </style>
        </head>
        <body>
            <h1>ETUSIVU!</h1>
            <div class="time-box" id="clock">Haetaan kellonaikaa...</div>

            <script>
                function updateClock() {
                    fetch('/time')
                        .then(response => response.json())
                        .then(data => {
                            document.getElementById('clock').innerText = "SQL-serverin aika: " + data.time;
                        });
                }
                setInterval(updateClock, 1000); // Päivitä joka sekunti
                updateClock(); // Ensimmäinen haku heti
            </script>
        </body>
    </html>
    """

@app.route('/time')
def get_time():
    conn = mysql.connector.connect(
        host="localhost",
        user="riku",
        password="kahdeksan",
        database="exampledb"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT NOW();")
    time_result = cursor.fetchone()
    cursor.close()
    conn.close()
    return jsonify({'time': str(time_result[0])})
