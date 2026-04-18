from flask import Flask, request, jsonify
from flask_cors import CORS
from scheduler import generate_study_plan
from utils import format_timetable

app = Flask(__name__)
# Enable CORS for all routes (to allow frontend connection without proxy restrictions)
CORS(app)

# In-memory store for generated plan data (No database required)
in_memory_plan = []

@app.route('/generate-plan', methods=['POST'])
def generate_plan_api():
    """
    Generates study plan. Expects JSON in format:
    {
        "subjects": [{"name": "Math", "exam_date": "2026-05-01", "difficulty": "Hard"}...],
        "total_hours": 4
    }
    """
    global in_memory_plan
    data = request.json
    
    if not data or 'subjects' not in data:
        return jsonify({"error": "Invalid format. 'subjects' key is missing."}), 400
        
    subjects = data.get('subjects', [])
    try:
        total_hours = float(data.get('total_hours', 4.0))
    except ValueError:
        total_hours = 4.0
    
    # Generate schedule utilizing ML tree and Priority Algorithm
    raw_schedule = generate_study_plan(subjects, total_hours)
    
    # Clean logic with helper methods for frontend formatting
    formatted_schedule = format_timetable(raw_schedule)
    
    # Save the active generated plan in memory
    in_memory_plan = formatted_schedule
    
    return jsonify({
        "message": "Study plan successfully generated",
        "plan": in_memory_plan
    }), 200

@app.route('/update-progress', methods=['PUT'])
def update_progress_api():
    """
    Updates the completed state of a particular subject in memory.
    """
    global in_memory_plan
    data = request.json
    subject_name = data.get('subject')
    completed_status = data.get('completed', True)
    
    for item in in_memory_plan:
        if item['subject'] == subject_name:
            item['completed'] = completed_status
            return jsonify({
                "message": f"Updated status for {subject_name}", 
                "plan": in_memory_plan
            }), 200
            
    return jsonify({"error": "Subject not found in current plan."}), 404

if __name__ == '__main__':
    # Start the simple app on localhost 5000
    app.run(debug=True, port=5000)
