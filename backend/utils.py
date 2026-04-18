from datetime import datetime

def calculate_days_left(exam_date_str):
    """
    Calculates the number of days left from today until the exam date.
    Returns at least 1, as per requirement, to avoid division by zero.
    """
    try:
        # Assuming format YYYY-MM-DD
        exam_date = datetime.strptime(exam_date_str, '%Y-%m-%d').date()
        today = datetime.today().date()
        days_left = (exam_date - today).days
        
        # If days_left <= 0, set to 1
        if days_left <= 0:
            return 1
        return days_left
    except (ValueError, TypeError):
        # Fallback in case of incorrect format
        return 1

def format_timetable(subjects_schedule):
    """
    Formats the scheduled results for frontend rendering.
    """
    formatted = []
    for sched in subjects_schedule:
        formatted.append({
            "subject": sched["subject"],
            "priority": round(sched["priority"], 2),
            "allocated_hours": round(sched["allocated_hours"], 1),
            "focus_level": sched["focus_level"],
            "completed": False
        })
    return formatted
