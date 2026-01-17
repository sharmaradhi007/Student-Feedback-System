"""
Data Handler Module
Handles all file-based storage and retrieval of feedback data
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Any

DATA_FILE = 'data/feedbacks.json'
CONFIG_FILE = 'data/config.json'

# Initialize default config
DEFAULT_CONFIG = {
    'subjects': ['Mathematics', 'Science', 'English', 'History', 'Computer Science'],
    'faculties': ['Dr. Smith', 'Prof. Johnson', 'Dr. Williams', 'Ms. Brown', 'Mr. Davis'],
    'rating_scale': 5
}


def initialize_system():
    """Initialize the system by creating necessary files and directories"""
    os.makedirs('data', exist_ok=True)
    
    # Initialize config file if it doesn't exist
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
    
    # Initialize feedback file if it doesn't exist
    if not os.path.exists(DATA_FILE):
        save_feedbacks([])


def load_feedbacks() -> List[Dict[str, Any]]:
    """Load all feedbacks from JSON file"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading feedbacks: {e}")
        return []


def save_feedbacks(feedbacks: List[Dict[str, Any]]):
    """Save feedbacks to JSON file"""
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(feedbacks, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving feedbacks: {e}")
        return False


def add_feedback(feedback_data: Dict[str, Any]) -> bool:
    """Add new feedback to the system"""
    try:
        feedbacks = load_feedbacks()
        
        # Add timestamp and ID
        feedback_data['id'] = len(feedbacks) + 1
        feedback_data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        feedbacks.append(feedback_data)
        return save_feedbacks(feedbacks)
    except Exception as e:
        print(f"Error adding feedback: {e}")
        return False


def get_feedback_by_id(feedback_id: int) -> Dict[str, Any]:
    """Get a specific feedback by ID"""
    feedbacks = load_feedbacks()
    for feedback in feedbacks:
        if feedback.get('id') == feedback_id:
            return feedback
    return None


def filter_feedbacks(subject: str = None, faculty: str = None) -> List[Dict[str, Any]]:
    """Filter feedbacks by subject and/or faculty"""
    feedbacks = load_feedbacks()
    filtered = feedbacks
    
    if subject and subject != 'All':
        filtered = [f for f in filtered if f.get('subject') == subject]
    
    if faculty and faculty != 'All':
        filtered = [f for f in filtered if f.get('faculty') == faculty]
    
    return filtered


def get_statistics() -> Dict[str, Any]:
    """Get statistics about all feedbacks"""
    feedbacks = load_feedbacks()
    
    if not feedbacks:
        return {
            'total_feedbacks': 0,
            'average_rating': 0,
            'subjects': {},
            'faculties': {}
        }
    
    total = len(feedbacks)
    avg_rating = sum(f.get('rating', 0) for f in feedbacks) / total if total > 0 else 0
    
    # Subject statistics
    subjects_stats = {}
    for feedback in feedbacks:
        subject = feedback.get('subject', 'Unknown')
        if subject not in subjects_stats:
            subjects_stats[subject] = {'count': 0, 'total_rating': 0}
        subjects_stats[subject]['count'] += 1
        subjects_stats[subject]['total_rating'] += feedback.get('rating', 0)
    
    # Faculty statistics
    faculties_stats = {}
    for feedback in feedbacks:
        faculty = feedback.get('faculty', 'Unknown')
        if faculty not in faculties_stats:
            faculties_stats[faculty] = {'count': 0, 'total_rating': 0}
        faculties_stats[faculty]['count'] += 1
        faculties_stats[faculty]['total_rating'] += feedback.get('rating', 0)
    
    return {
        'total_feedbacks': total,
        'average_rating': round(avg_rating, 2),
        'subjects': subjects_stats,
        'faculties': faculties_stats
    }


def load_config() -> Dict[str, Any]:
    """Load configuration"""
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
        return DEFAULT_CONFIG
    except Exception as e:
        print(f"Error loading config: {e}")
        return DEFAULT_CONFIG


def save_config(config: Dict[str, Any]) -> bool:
    """Save configuration"""
    try:
        os.makedirs('data', exist_ok=True)
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving config: {e}")
        return False


def delete_feedback(feedback_id: int) -> bool:
    """Delete a feedback by ID"""
    try:
        feedbacks = load_feedbacks()
        feedbacks = [f for f in feedbacks if f.get('id') != feedback_id]
        return save_feedbacks(feedbacks)
    except Exception as e:
        print(f"Error deleting feedback: {e}")
        return False


# Initialize system on import
initialize_system()
