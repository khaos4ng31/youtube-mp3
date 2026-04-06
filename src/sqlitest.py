import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/user-details")
def get_user_details():
    # SOURCE: User-provided input
    username = request.args.get('username')
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # VULNERABILITY: String formatting allows SQL Injection
    # SINK: cursor.execute()
    query = "SELECT * FROM users WHERE username = '%s'" % username
    cursor.execute(query)
    
    return str(cursor.fetchone())

if __name__ == "__main__":
    app.run()
