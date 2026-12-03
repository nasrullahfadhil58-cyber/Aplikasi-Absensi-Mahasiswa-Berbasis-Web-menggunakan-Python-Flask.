from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db
from datetime import date

app = Flask(__name__)
app.secret_key = "sihadir-development-key"
init_db()

@app.route("/")
def dashboard():
    db = get_db()
    total_students = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    today = date.today().isoformat()
    today_records = db.execute(
        "SELECT COUNT(*) FROM attendance WHERE attendance_date = ?", (today,)
    ).fetchone()[0]
    present = db.execute(
        "SELECT COUNT(*) FROM attendance WHERE attendance_date = ? AND status = 'Hadir'",
        (today,)
    ).fetchone()[0]
    recent = db.execute("""
        SELECT a.attendance_date, s.nim, s.name, a.status, a.note
        FROM attendance a JOIN students s ON s.id = a.student_id
        ORDER BY a.attendance_date DESC, a.id DESC LIMIT 8
    """).fetchall()
    return render_template("dashboard.html", total_students=total_students,
                           today_records=today_records, present=present, recent=recent,
                           today=today)

@app.route("/students", methods=["GET", "POST"])
def students():
    db = get_db()
    if request.method == "POST":
        nim = request.form.get("nim", "").strip()
        name = request.form.get("name", "").strip()
        study_program = request.form.get("study_program", "").strip()
        if not nim or not name or not study_program:
            flash("NIM, nama, dan program studi wajib diisi.", "error")
        else:
            try:
                db.execute("INSERT INTO students (nim, name, study_program) VALUES (?, ?, ?)",
                           (nim, name, study_program))
                db.commit()
                flash("Data mahasiswa berhasil ditambahkan.", "success")
                return redirect(url_for("students"))
            except Exception:
                db.rollback()
                flash("NIM sudah terdaftar atau data tidak valid.", "error")
    rows = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("students.html", students=rows)

@app.post("/students/<int:student_id>/delete")
def delete_student(student_id):
    db = get_db()
    db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    db.commit()
    flash("Data mahasiswa dan catatan absensinya berhasil dihapus.", "success")
    return redirect(url_for("students"))

@app.route("/attendance", methods=["GET", "POST"])
def attendance():
    db = get_db()
    if request.method == "POST":
        student_id = request.form.get("student_id")
        attendance_date = request.form.get("attendance_date")
        status = request.form.get("status")
        note = request.form.get("note", "").strip()
        if not student_id or not attendance_date or status not in ("Hadir", "Izin", "Sakit", "Alpa"):
            flash("Lengkapi data absensi dengan benar.", "error")
        else:
            try:
                db.execute("""INSERT INTO attendance
                    (student_id, attendance_date, status, note) VALUES (?, ?, ?, ?)""",
                    (student_id, attendance_date, status, note))
                db.commit()
                flash("Absensi berhasil disimpan.", "success")
                return redirect(url_for("attendance"))
            except Exception:
                db.rollback()
                flash("Mahasiswa tersebut sudah memiliki catatan pada tanggal itu.", "error")
    student_rows = db.execute("SELECT * FROM students ORDER BY name").fetchall()
    records = db.execute("""
        SELECT a.id, a.attendance_date, s.nim, s.name, a.status, a.note
        FROM attendance a JOIN students s ON s.id = a.student_id
        ORDER BY a.attendance_date DESC, a.id DESC
    """).fetchall()
    return render_template("attendance.html", students=student_rows, records=records,
                           today=date.today().isoformat())

@app.post("/attendance/<int:record_id>/delete")
def delete_attendance(record_id):
    db = get_db()
    db.execute("DELETE FROM attendance WHERE id = ?", (record_id,))
    db.commit()
    flash("Catatan absensi berhasil dihapus.", "success")
    return redirect(url_for("attendance"))

@app.route("/recap")
def recap():
    db = get_db()
    selected_date = request.args.get("date", "").strip()
    query = """
        SELECT a.attendance_date, s.nim, s.name, s.study_program, a.status, a.note
        FROM attendance a JOIN students s ON s.id = a.student_id
    """
    params = ()
    if selected_date:
        query += " WHERE a.attendance_date = ?"
        params = (selected_date,)
    query += " ORDER BY a.attendance_date DESC, s.name"
    records = db.execute(query, params).fetchall()
    return render_template("recap.html", records=records, selected_date=selected_date)

if __name__ == "__main__":
    app.run(debug=True)
