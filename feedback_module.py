"""
Feedback Module
Handles feedback submission and validation
"""

from typing import Tuple, Dict, Any
from data_handler import add_feedback, load_config


def validate_feedback(feedback_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate feedback data
    Returns: (is_valid, error_message)
    """
    # Check subject
    if not feedback_data.get('subject') or feedback_data['subject'].strip() == '':
        return False, "Subject is required"
    
    # Check faculty
    if not feedback_data.get('faculty') or feedback_data['faculty'].strip() == '':
        return False, "Faculty is required"
    
    # Check rating
    rating = feedback_data.get('rating')
    config = load_config()
    max_rating = config.get('rating_scale', 5)
    
    try:
        rating = int(rating)
        if rating < 1 or rating > max_rating:
            return False, f"Rating must be between 1 and {max_rating}"
    except (ValueError, TypeError):
        return False, "Rating must be a valid number"
    
    # Check comment (if provided)
    comment = feedback_data.get('comment', '').strip()
    if comment and len(comment) > 500:
        return False, "Comment must be less than 500 characters"
    
    # Check name (if not anonymous)
    if not feedback_data.get('is_anonymous', False):
        if not feedback_data.get('name') or feedback_data['name'].strip() == '':
            return False, "Name is required for non-anonymous feedback"
    
    return True, ""


def submit_feedback(subject: str, faculty: str, rating: int, comment: str = "", 
                   name: str = "", is_anonymous: bool = False) -> Tuple[bool, str]:
    """
    Submit new feedback
    Returns: (success, message)
    """
    feedback_data = {
        'subject': subject.strip(),
        'faculty': faculty.strip(),
        'rating': rating,
        'comment': comment.strip(),
        'name': name.strip() if not is_anonymous else "Anonymous",
        'is_anonymous': is_anonymous
    }
    
    # Validate
    is_valid, error_msg = validate_feedback(feedback_data)
    if not is_valid:
        return False, error_msg
    
    # Save
    if add_feedback(feedback_data):
        return True, "Feedback submitted successfully!"
    else:
        return False, "Error saving feedback. Please try again."


def get_feedback_summary(feedback: Dict[str, Any]) -> str:
    """Get a summary of feedback as text"""
    return f"""
Subject: {feedback.get('subject', 'N/A')}
Faculty: {feedback.get('faculty', 'N/A')}
Rating: {feedback.get('rating', 'N/A')}/5
Submitted by: {feedback.get('name', 'N/A')}
Date: {feedback.get('timestamp', 'N/A')}
Comment: {feedback.get('comment', 'No comment')}
    """.strip()
