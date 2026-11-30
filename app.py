from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
from pathlib import Path
app=Flask(__name__)
DB_PATH=Path(__file__).parent/"students.db"
def get_db():
    c=sqlite3.connect(DB_PATH); c.row_factory=sqlite3.Row; return c
def init_db():
    with get_db() as db:
        db.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE, course TEXT NOT NULL)")
        db.commit()
@app.route("/")
def index():
    with get_db() as db: students=db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("index.html",students=students)
@app.route("/students",methods=["POST"])
def add_student():
    name=request.form.get("name","").strip(); email=request.form.get("email","").strip(); course=request.form.get("course","").strip()
    if not all([name,email,course]): return "All fields are required",400
    try:
        with get_db() as db: db.execute("INSERT INTO students(name,email,course) VALUES(?,?,?)",(name,email,course)); db.commit()
    except sqlite3.IntegrityError: return "Email already exists",409
    return redirect(url_for("index"))
@app.route("/students/<int:student_id>/delete",methods=["POST"])
def delete_student(student_id):
    with get_db() as db: db.execute("DELETE FROM students WHERE id=?",(student_id,)); db.commit()
    return redirect(url_for("index"))
@app.route("/health")
def health():
    try:
        with get_db() as db: db.execute("SELECT 1")
        return jsonify(status="healthy",database="reachable"),200
    except Exception as exc: return jsonify(status="unhealthy",error=str(exc)),500
if __name__=="__main__":
    init_db(); app.run(host="0.0.0.0",port=5000,debug=False)
