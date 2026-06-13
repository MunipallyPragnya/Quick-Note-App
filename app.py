from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Note Model
class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(500), nullable=False)

# Create Database Tables
with app.app_context():
    db.create_all()

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Get All Notes
@app.route('/notes', methods=['GET'])
def get_notes():
    notes = Note.query.all()

    notes_list = []

    for note in notes:
        notes_list.append({
            "id": note.id,
            "content": note.content
        })

    return jsonify(notes_list)

# Save Note
@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json()

    content = data.get('content')

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    note = Note(content=content)

    db.session.add(note)
    db.session.commit()

    return jsonify({
        "message": "Note saved successfully"
    }), 201

if __name__ == '__main__':
    app.run(debug=True)