from flask import Flask, render_template, request, redirect, url_for
import sqlite3
app = Flask(__name__)
def get_db_connection():
    con = sqlite3.connect('students.db')
    con.row_factory = sqlite3.Row
    return con
@app.route('/', methods=['GET','POST'])
def index():
    con = get_db_connection()
    cur = con.cursor()
    if request.method == 'POST':
        name=request.form['name']
        roll=request.form['roll']
        course=request.form['course']
        cur.execute("INSERT INTO students(name,roll,course)VALUES(?,?,?)",(name,roll,course))
        con.commit()
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    con.close()
    return render_template('index.html',students=students)
if __name__ =='__main__':
    @app.route('/delete/<int:id>')
    def delete(id):
        con = get_db_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM students WHERE id=?",(id,))
        con.commit()
        con.close()
        return redirect(url_for('index'))
    @app.route('/edit/<int:id>',methods = ['GET'])
    def edit(id):
        con = get_db_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM students WHERE id=?",(id,))
        student = cur.fetchone()
        con.close()
        return render_template('edit.html',student=student)
    
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    roll = request.form['roll']
    course = request.form['course']

    con = get_db_connection()
    cur = con.cursor()
    cur.execute("UPDATE students SET name=?, roll=?, course=? WHERE id=?",
                (name, roll, course, id))
    con.commit()
    con.close()

    return redirect(url_for('index'))


if __name__== '__main__':
    app.run(debug=True)