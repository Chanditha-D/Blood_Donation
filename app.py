from flask import Flask, request, jsonify
from flask_mysqldb import MySQL # type: ignore

app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'roottoor'
app.config['MYSQL_DB'] = 'blood_tbl'
mysql = MySQL(app)
@app.route('/')
def index():
    return "Welcome to the Blood Donation System"

@app.route('/register', methods=['POST'])
def register():
    # Registration logic goes here
    data=request.get_json()
    name= data['name']
    usn = data['usn']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (name, usn) VALUES (%s, %s)", (name, usn))
    mysql.connection.commit()
    cur.close()
    return "User registered successfully"

@app.route('/login', methods=['GET'])
def login():
    data = request.get_json()
    name= data['name']
    usn = data['usn']
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE usn = %s and name = %s", (usn, name))
    user = cur.fetchall()
    cur.close()
    if user:
        return "User found"
    else:
        return "User not found"
    
@app.route('/update_biodata', methods=['POST'])
def update_biodata():
    data = request.get_json()
    usn = data['usn']
    dob = data['dob']
    bloodgrp = data['bloodgrp']
    gender = data['gender']
    contact = data['contact']
    location = data['location']
    brole = data['brole']
    cur = mysql.connection.cursor()
    cur.execute("UPDATE users SET dob = %s, bloodgrp = %s, gender = %s, contact = %s, location = %s, brole = %s WHERE usn = %s", (dob, bloodgrp, gender, contact, location, brole, usn))
    mysql.connection.commit()
    cur.close()
    return "Biodata updated successfully"

@app.route('/getdata', methods=['GET'])

if __name__ == '__main__':
    app.run(debug=True)