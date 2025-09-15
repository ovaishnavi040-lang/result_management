from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error

db_config = {
    'host': 'localhost',
    'database': 'result',
    'user': 'root',
    'password': 'root'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

app = Flask(__name__)

@app.route('/')
def sign_up():
    return render_template('index.html')

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    password = request.form['password']

    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO login (username, password) VALUES (%s, %s)",
                (username, password)
            )
            connection.commit()
            return render_template('dashboard.html')
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."


@app.route('/resultpage', methods=['GET', 'POST'])
def contact():
    return render_template('resultpage.html')

@app.route('/loginpage', methods=['GET', 'POST'])
def employeedetails():
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM student")
            students = cursor.fetchall()
            return render_template('dashboard.html', students=students)
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."

@app.route('/viewresultpage', methods=['GET', 'POST'])
def employee():
    return render_template('viewresultpage.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')
    


if __name__ == '__main__':
    app.run(debug=True)
