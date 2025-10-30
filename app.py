# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from tracker_core import StudentTracker

app = Flask(__name__)
app.secret_key = "trackersecret"   # change to env var in production

tracker = StudentTracker()

@app.route('/')
def index():
    # Render home with list of students
    students = list(tracker.students.values())
    return render_template('index.html', students=students)

# Show add-student page (GET) and handle submission (POST)
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        roll = request.form.get('roll_number', '').strip()   # note: use 'roll_number'
        if not name or not roll:
            flash("Name and Roll Number are required.")
            return redirect(url_for('add_student'))
        if tracker.add_student(name, roll):
            flash("Student added successfully!")
            return redirect(url_for('index'))
        else:
            flash("Roll number already exists.")
            return redirect(url_for('add_student'))
    # GET
    return render_template('add_student.html')

# Add grades (GET shows form; POST processes)
@app.route('/add_grades/<roll_number>', methods=['GET', 'POST'])
def add_grades(roll_number):
    student = tracker.get_student(roll_number)
    if not student:
        flash("Student not found.")
        return redirect(url_for('index'))

    if request.method == 'POST':
        # Accept math, science, english (optional fields)
        for subject in ['Math', 'Science', 'English']:
            field = subject.lower()
            val = request.form.get(field)
            if val is not None and val != '':
                try:
                    score = float(val)
                except ValueError:
                    flash(f"Invalid value for {subject}.")
                    return redirect(url_for('add_grades', roll_number=roll_number))
                if not (0 <= score <= 100):
                    flash(f"{subject} grade must be 0–100.")
                    return redirect(url_for('add_grades', roll_number=roll_number))
                tracker.add_grade(roll_number, subject, score)
        flash("Grades updated.")
        return redirect(url_for('view_student', roll_number=roll_number))

    # GET: show add grade form
    return render_template('add_grades.html', student=student)

# View student details
@app.route('/view_student/<roll_number>')
def view_student(roll_number):
    student = tracker.get_student(roll_number)
    if not student:
        flash("Student not found.")
        return redirect(url_for('index'))
    return render_template('view_student.html', student=student)

# Optional: direct POST form to search/view student (if you use a small form on index)
@app.route('/search_student', methods=['POST'])
def search_student():
    roll = request.form.get('roll_number', '').strip()
    if not roll:
        flash("Enter a roll number.")
        return redirect(url_for('index'))
    return redirect(url_for('view_student', roll_number=roll))

if __name__ == "__main__":
    app.run(debug=True)
