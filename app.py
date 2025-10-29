from flask import Flask, request, jsonify, render_template
import csv
import os

app = Flask(__name__)

# CSV file to store answers
CSV_FILE = 'quiz_answers.csv'

# Ensure CSV file exists with headers
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Name', 'Q1', 'Q2', 'Q3', 'Q4', 'Score'])

# Correct answers
CORRECT_ANSWERS = {
    'q1': 'A',  # Sensation
    'q2': 'B',  # Pupil
    'q3': 'A',  # Vestibular
    'q4': 'B'   # Sensory adaptation
}

# Grade answers
def grade_answers(submitted):
    result = {}
    score = 0
    for q, correct in CORRECT_ANSWERS.items():
        student_ans = submitted.get(q, '')
        if student_ans == correct:
            result[q] = f"{student_ans} (Correct)"
            score += 1
        else:
            result[q] = f"{student_ans} (Wrong, Correct: {correct})"
    result['Score'] = f"{score}/{len(CORRECT_ANSWERS)}"
    return result

# Serve HTML page
@app.route('/')
def index():
    return render_template('index.html')

# Handle submissions
@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    student_name = data.get('name', 'No Name')
    answers = data.get('answers', {})

    graded = grade_answers(answers)

    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            student_name,
            graded['q1'],
            graded['q2'],
            graded['q3'],
            graded['q4'],
            graded['Score']
        ])

    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    # Use host=0.0.0.0 if you want classmates on the same Wi-Fi to access
    app.run(debug=True)
