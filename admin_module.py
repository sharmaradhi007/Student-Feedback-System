"""
Admin Module
Handles admin operations and analytics
"""

from typing import List, Dict, Any
from data_handler import (load_feedbacks, filter_feedbacks, get_statistics, 
                         delete_feedback, load_config)


class AdminDashboard:
    """Admin panel for viewing and analyzing feedback"""
    
    @staticmethod
    def get_all_feedbacks() -> List[Dict[str, Any]]:
        """Get all feedbacks"""
        return load_feedbacks()
    
    @staticmethod
    def get_filtered_feedbacks(subject: str = None, faculty: str = None) -> List[Dict[str, Any]]:
        """Get filtered feedbacks"""
        return filter_feedbacks(subject, faculty)
    
    @staticmethod
    def get_dashboard_stats() -> Dict[str, Any]:
        """Get statistics for dashboard"""
        return get_statistics()
    
    @staticmethod
    def delete_feedback_item(feedback_id: int) -> bool:
        """Delete a feedback"""
        return delete_feedback(feedback_id)
    
    @staticmethod
    def get_subject_analysis() -> Dict[str, Any]:
        """Get detailed analysis by subject"""
        feedbacks = load_feedbacks()
        analysis = {}
        
        for feedback in feedbacks:
            subject = feedback.get('subject', 'Unknown')
            if subject not in analysis:
                analysis[subject] = {
                    'count': 0,
                    'ratings': [],
                    'average_rating': 0,
                    'comments': []
                }
            
            analysis[subject]['count'] += 1
            analysis[subject]['ratings'].append(feedback.get('rating', 0))
            if feedback.get('comment'):
                analysis[subject]['comments'].append(feedback.get('comment'))
        
        # Calculate averages
        for subject in analysis:
            ratings = analysis[subject]['ratings']
            if ratings:
                analysis[subject]['average_rating'] = round(sum(ratings) / len(ratings), 2)
        
        return analysis
    
    @staticmethod
    def get_faculty_analysis() -> Dict[str, Any]:
        """Get detailed analysis by faculty"""
        feedbacks = load_feedbacks()
        analysis = {}
        
        for feedback in feedbacks:
            faculty = feedback.get('faculty', 'Unknown')
            if faculty not in analysis:
                analysis[faculty] = {
                    'count': 0,
                    'ratings': [],
                    'average_rating': 0,
                    'comments': []
                }
            
            analysis[faculty]['count'] += 1
            analysis[faculty]['ratings'].append(feedback.get('rating', 0))
            if feedback.get('comment'):
                analysis[faculty]['comments'].append(feedback.get('comment'))
        
        # Calculate averages
        for faculty in analysis:
            ratings = analysis[faculty]['ratings']
            if ratings:
                analysis[faculty]['average_rating'] = round(sum(ratings) / len(ratings), 2)
        
        return analysis
    
    @staticmethod
    def export_feedbacks_text() -> str:
        """Export all feedbacks as text"""
        feedbacks = load_feedbacks()
        text = "STUDENT FEEDBACK REPORT\n"
        text += "=" * 50 + "\n\n"
        
        for idx, feedback in enumerate(feedbacks, 1):
            text += f"Feedback #{idx}\n"
            text += f"Subject: {feedback.get('subject', 'N/A')}\n"
            text += f"Faculty: {feedback.get('faculty', 'N/A')}\n"
            text += f"Rating: {feedback.get('rating', 'N/A')}/5\n"
            text += f"Submitted by: {feedback.get('name', 'N/A')}\n"
            text += f"Date: {feedback.get('timestamp', 'N/A')}\n"
            text += f"Comment: {feedback.get('comment', 'No comment')}\n"
            text += "-" * 50 + "\n\n"
        
        return text
    
    @staticmethod
    def get_performance_metrics() -> Dict[str, Any]:
        """Get performance metrics"""
        feedbacks = load_feedbacks()
        
        if not feedbacks:
            return {
                'total_feedbacks': 0,
                'average_rating': 0,
                'highest_rated_faculty': 'N/A',
                'lowest_rated_faculty': 'N/A',
                'highest_rated_subject': 'N/A',
                'lowest_rated_subject': 'N/A'
            }
        
        # Faculty ratings
        faculty_ratings = {}
        for feedback in feedbacks:
            faculty = feedback.get('faculty', 'Unknown')
            if faculty not in faculty_ratings:
                faculty_ratings[faculty] = []
            faculty_ratings[faculty].append(feedback.get('rating', 0))
        
        # Subject ratings
        subject_ratings = {}
        for feedback in feedbacks:
            subject = feedback.get('subject', 'Unknown')
            if subject not in subject_ratings:
                subject_ratings[subject] = []
            subject_ratings[subject].append(feedback.get('rating', 0))
        
        # Calculate averages
        faculty_avgs = {k: sum(v) / len(v) for k, v in faculty_ratings.items()}
        subject_avgs = {k: sum(v) / len(v) for k, v in subject_ratings.items()}
        
        highest_faculty = max(faculty_avgs, key=faculty_avgs.get) if faculty_avgs else 'N/A'
        lowest_faculty = min(faculty_avgs, key=faculty_avgs.get) if faculty_avgs else 'N/A'
        highest_subject = max(subject_avgs, key=subject_avgs.get) if subject_avgs else 'N/A'
        lowest_subject = min(subject_avgs, key=subject_avgs.get) if subject_avgs else 'N/A'
        
        avg_rating = sum(f.get('rating', 0) for f in feedbacks) / len(feedbacks)
        
        return {
            'total_feedbacks': len(feedbacks),
            'average_rating': round(avg_rating, 2),
            'highest_rated_faculty': highest_faculty,
            'lowest_rated_faculty': lowest_faculty,
            'highest_rated_subject': highest_subject,
            'lowest_rated_subject': lowest_subject
        }


# Instantiate admin dashboard for easy access

admin = AdminDashboard()
