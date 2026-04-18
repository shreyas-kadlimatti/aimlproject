from utils import calculate_days_left
from model import predict_focus_level

def calculate_priority(difficulty_val, days_left):
    """
    Algorithm: Priority = (10 / days_left) + difficulty
    High priority indicates subject needs more current hours allocated.
    """
    # Prevent divide by zero (although utils handles this)
    if days_left <= 0:
        days_left = 1
    return (10 / days_left) + difficulty_val

def generate_study_plan(subjects_data, total_available_hours):
    """
    Takes a list of subjects and total daily study hours available,
    returns prioritized list of subjects with study times and focus levels.
    """
    difficulty_map = {
        "easy": 1,
        "medium": 2,
        "hard": 3
    }
    
    scheduled_subjects = []
    total_priority = 0
    
    # 1. Evaluate metrics per subject
    for subject in subjects_data:
        diff_str = str(subject.get("difficulty", "medium")).lower()
        diff_val = difficulty_map.get(diff_str, 2)
        
        exam_date = subject.get("exam_date", "")
        days_left = calculate_days_left(exam_date)
        
        priority = calculate_priority(diff_val, days_left)
        total_priority += priority
        
        past_score = int(subject.get("past_score", 50)) 
        focus_level = predict_focus_level(diff_val, past_score)
        
        scheduled_subjects.append({
            "subject": subject.get("name", "Unknown"),
            "priority": priority,
            "focus_level": focus_level,
        })
        
    # 2. Sort subjects by priority (descending)
    scheduled_subjects = sorted(scheduled_subjects, key=lambda x: x["priority"], reverse=True)
    
    # 3. Allocate study hours proportionally based on cumulative priority
    for sub in scheduled_subjects:
        if total_priority > 0:
            sub["allocated_hours"] = (sub["priority"] / total_priority) * total_available_hours
        else:
            # Fallback if no subjects logic could compute priority
            sub["allocated_hours"] = total_available_hours / max(1, len(scheduled_subjects))
            
    return scheduled_subjects
