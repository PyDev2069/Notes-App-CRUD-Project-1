from flask import Blueprint, request, jsonify
from database import get_db_connection

notes_bp = Blueprint('notes',__name__)

@notes_bp.route('/api/notes', methods=['POST'])
def add_note():
    data = request.get_json()
    name = data.get('name')
    note = data.get('note')
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (name,note) VALUES (?,?)",
        (name,note)
    )
    conn.commit()
    conn.close()
    return jsonify({"Message":"Your note has been successfully added"})
