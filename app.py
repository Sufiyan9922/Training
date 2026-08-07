from flask import Flask, render_template
import pymysql

app = Flask(__name__)

# MySQL Connection
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="company",
    cursorclass=pymysql.cursors.DictCursor
)

@app.route("/")
def home():

    cursor = connection.cursor()

    query = "SELECT * FROM employees"

    cursor.execute(query)

    employees = cursor.fetchall()

    cursor.close()

    return render_template("index.html", employees=employees)

if __name__ == "__main__":
    app.run(debug=True)