from flask import Flask, render_template, redirect, request, session, url_for, jsonify, send_file
from interview_ai import generate_questions_and_answers
import json
import io
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'prepmate_secret_key'

@app.route('/')
def index():
    if 'username' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('home'))

@app.route('/prepmate_logo.svg')
def serve_logo():
    return send_file(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prepmate_logo.svg'), mimetype='image/svg+xml')

@app.route('/prepmate_illustration.svg')
def serve_illustration():
    return send_file(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prepmate_illustration.svg'), mimetype='image/svg+xml')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        interview_id = request.form['interview_id']
        
        session['username'] = username
        session['interview_id'] = interview_id
        
        return redirect(url_for('home'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('interview_id', None)
    return redirect(url_for('login'))

@app.route('/home')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('home.html')

@app.route('/interview_input')
def interview_input():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('interview_input.html', username=session['username'])

@app.route('/generate', methods=['POST'])
def generate():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    role = request.form['role']
    questions, answers = generate_questions_and_answers(role)
    
    # Store in session for download functionality
    session['last_questions'] = questions
    session['last_answers'] = answers
    session['last_role'] = role
    
    return render_template('results.html', 
                         role=role, 
                         questions=questions, 
                         answers=answers,
                         username=session['username'])

@app.route('/download/<format_type>')
def download_interview(format_type):
    if 'username' not in session or 'last_questions' not in session:
        return redirect(url_for('login'))
    
    questions = session.get('last_questions', [])
    answers = session.get('last_answers', [])
    role = session.get('last_role', 'Unknown Role')
    username = session.get('username', 'User')
    
    if format_type == 'json':
        data = {
            'role': role,
            'username': username,
            'generated_at': datetime.now().isoformat(),
            'questions_and_answers': [
                {
                    'question': q,
                    'answer': a if i < len(answers) else 'No answer provided'
                }
                for i, (q, a) in enumerate(zip(questions, answers))
            ]
        }
        
        output = io.StringIO()
        json.dump(data, output, indent=2)
        output.seek(0)
        
        return send_file(
            io.BytesIO(output.getvalue().encode()),
            mimetype='application/json',
            as_attachment=True,
            download_name=f'interview_{role.replace(" ", "_")}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        )
    
    elif format_type == 'txt':
        content = f"Interview Questions and Answers\n"
        content += f"Role: {role}\n"
        content += f"User: {username}\n"
        content += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        content += "=" * 50 + "\n\n"
        
        for i, question in enumerate(questions, 1):
            content += f"Q{i}: {question}\n\n"
            if i <= len(answers):
                content += f"A{i}: {answers[i-1]}\n\n"
            else:
                content += f"A{i}: [Your answer here]\n\n"
            content += "-" * 30 + "\n\n"
        
        return send_file(
            io.BytesIO(content.encode()),
            mimetype='text/plain',
            as_attachment=True,
            download_name=f'interview_{role.replace(" ", "_")}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
        )

@app.route('/upload_voice', methods=['POST'])
def upload_voice():
    if 'username' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'voice_file' not in request.files:
        return jsonify({'error': 'No voice file uploaded'}), 400
    
    voice_file = request.files['voice_file']
    if voice_file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Here you would process the voice file
    # For now, we'll just acknowledge the upload
    return jsonify({'message': 'Voice file uploaded successfully', 'filename': voice_file.filename})

if __name__ == '__main__':
    app.run(debug=True)

