import requests
import json
from django.conf import settings
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class AICategoryService:
    """Service for AI-powered complaint categorization"""
    
    @staticmethod
    def categorize_complaint(title: str, description: str) -> Dict[str, any]:
        """
        Categorize a complaint using AI/NLP
        Returns: {'category': str, 'confidence': float, 'urgency': str}
        """
        try:
            # This is a mock implementation
            # In production, you would integrate with OpenAI, Google AI, or similar
            
            # Simple keyword-based categorization for demo
            text = f"{title} {description}".lower()
            
            categories = {
                'Road Issues': ['road', 'pothole', 'street', 'traffic', 'sign', 'light', 'crossing'],
                'Sanitation': ['garbage', 'waste', 'trash', 'dirty', 'clean', 'sanitation', 'dump'],
                'Water Issues': ['water', 'pipe', 'leak', 'supply', 'drainage', 'flood'],
                'Electricity': ['power', 'electricity', 'light', 'outage', 'wire', 'transformer'],
                'Public Safety': ['safety', 'security', 'crime', 'police', 'emergency', 'danger'],
                'Environment': ['pollution', 'air', 'noise', 'tree', 'park', 'green'],
                'Infrastructure': ['building', 'bridge', 'construction', 'repair', 'maintenance'],
                'Health': ['hospital', 'clinic', 'medical', 'health', 'disease', 'vaccination']
            }
            
            urgency_keywords = {
                'critical': ['emergency', 'urgent', 'danger', 'immediate', 'critical', 'accident'],
                'high': ['important', 'serious', 'damage', 'broken', 'blocked'],
                'medium': ['issue', 'problem', 'concern', 'complaint'],
                'low': ['suggestion', 'improvement', 'minor', 'small']
            }
            
            # Find best matching category
            best_category = 'General'
            best_score = 0
            
            for category, keywords in categories.items():
                score = sum(1 for keyword in keywords if keyword in text)
                if score > best_score:
                    best_score = score
                    best_category = category
            
            # Determine urgency
            urgency = 'medium'
            for level, keywords in urgency_keywords.items():
                if any(keyword in text for keyword in keywords):
                    urgency = level
                    break
            
            confidence = min(best_score / 5.0, 1.0)  # Normalize to 0-1
            
            return {
                'category': best_category,
                'confidence': confidence,
                'urgency': urgency,
                'analysis': f"Analyzed text: '{text[:100]}...'"
            }
            
        except Exception as e:
            logger.error(f"Error in AI categorization: {e}")
            return {
                'category': 'General',
                'confidence': 0.0,
                'urgency': 'medium',
                'analysis': f"Error in analysis: {str(e)}"
            }


class AIImageVerificationService:
    """Service for AI-powered image verification"""
    
    @staticmethod
    def verify_image(image_path: str) -> Dict[str, any]:
        """
        Verify and analyze an image using computer vision
        Returns: {'is_valid': bool, 'confidence': float, 'description': str, 'tags': List[str]}
        """
        try:
            # This is a mock implementation
            # In production, you would integrate with Google Vision API, AWS Rekognition, etc.
            
            # Mock verification logic
            import os
            if not os.path.exists(image_path):
                return {
                    'is_valid': False,
                    'confidence': 0.0,
                    'description': 'Image file not found',
                    'tags': []
                }
            
            # Mock analysis based on file size and extension
            file_size = os.path.getsize(image_path)
            file_ext = os.path.splitext(image_path)[1].lower()
            
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
            is_valid_format = file_ext in valid_extensions
            is_reasonable_size = 1024 < file_size < 10 * 1024 * 1024  # 1KB to 10MB
            
            is_valid = is_valid_format and is_reasonable_size
            confidence = 0.8 if is_valid else 0.2
            
            # Mock description and tags
            description = f"Image analysis: {file_ext} format, {file_size} bytes"
            tags = ['complaint', 'image', 'verification'] if is_valid else ['invalid', 'error']
            
            return {
                'is_valid': is_valid,
                'confidence': confidence,
                'description': description,
                'tags': tags
            }
            
        except Exception as e:
            logger.error(f"Error in AI image verification: {e}")
            return {
                'is_valid': False,
                'confidence': 0.0,
                'description': f"Error in analysis: {str(e)}",
                'tags': ['error']
            }


class AIChatbotService:
    """Service for AI-powered chatbot assistance"""
    
    @staticmethod
    def generate_response(user_message: str, context: Dict = None) -> Dict[str, str]:
        """
        Generate chatbot response
        Returns: {'response': str, 'suggestions': List[str]}
        """
        try:
            # This is a mock implementation
            # In production, you would integrate with OpenAI GPT, Google Bard, etc.
            
            message_lower = user_message.lower()
            
            # Simple keyword-based responses
            if any(word in message_lower for word in ['hello', 'hi', 'help']):
                response = "Hello! I'm here to help you with your civic complaints. How can I assist you today?"
                suggestions = [
                    "How do I submit a complaint?",
                    "What types of issues can I report?",
                    "How do I track my complaint status?"
                ]
            elif any(word in message_lower for word in ['submit', 'complaint', 'report']):
                response = "To submit a complaint, please provide: 1) A clear title, 2) Detailed description, 3) Select appropriate category, 4) Upload photos if available."
                suggestions = [
                    "What categories are available?",
                    "How do I upload photos?",
                    "Can I add my location?"
                ]
            elif any(word in message_lower for word in ['status', 'track', 'update']):
                response = "You can track your complaint status in your dashboard. Status updates include: Submitted, Under Review, In Progress, Resolved, or Rejected."
                suggestions = [
                    "How long does resolution take?",
                    "What if my complaint is rejected?",
                    "How do I get notifications?"
                ]
            elif any(word in message_lower for word in ['category', 'type', 'issue']):
                response = "Available categories include: Road Issues, Sanitation, Water Issues, Electricity, Public Safety, Environment, Infrastructure, and Health."
                suggestions = [
                    "What if my issue doesn't fit any category?",
                    "Can I change the category later?",
                    "How do I know which category to choose?"
                ]
            else:
                response = "I understand you need help. Could you please be more specific about what you'd like to know about the complaint system?"
                suggestions = [
                    "How do I submit a complaint?",
                    "What types of issues can I report?",
                    "How do I track my complaint status?",
                    "What categories are available?"
                ]
            
            return {
                'response': response,
                'suggestions': suggestions
            }
            
        except Exception as e:
            logger.error(f"Error in AI chatbot: {e}")
            return {
                'response': "I'm sorry, I'm having trouble understanding. Please try rephrasing your question.",
                'suggestions': ["How do I submit a complaint?", "What types of issues can I report?"]
            }
    
    @staticmethod
    def translate_text(text: str, target_language: str = 'en') -> str:
        """
        Translate text to target language
        """
        try:
            # This is a mock implementation
            # In production, you would integrate with Google Translate API, etc.
            
            if target_language == 'en':
                return text  # Already in English
            
            # Mock translation
            translations = {
                'es': f"[Spanish] {text}",
                'fr': f"[French] {text}",
                'hi': f"[Hindi] {text}",
                'bn': f"[Bengali] {text}"
            }
            
            return translations.get(target_language, text)
            
        except Exception as e:
            logger.error(f"Error in translation: {e}")
            return text


class AIPriorityService:
    """Service for AI-powered priority scoring"""
    
    @staticmethod
    def calculate_priority_score(complaint_data: Dict) -> float:
        """
        Calculate priority score for a complaint
        Returns: float between 0.0 and 1.0
        """
        try:
            score = 0.0
            
            # Urgency weight
            urgency_weights = {
                'critical': 1.0,
                'high': 0.8,
                'medium': 0.5,
                'low': 0.2
            }
            score += urgency_weights.get(complaint_data.get('urgency', 'medium'), 0.5) * 0.4
            
            # Category weight
            high_priority_categories = ['Public Safety', 'Water Issues', 'Electricity']
            category = complaint_data.get('category', '')
            if category in high_priority_categories:
                score += 0.3
            
            # Image presence weight
            if complaint_data.get('has_images', False):
                score += 0.1
            
            # Location weight (if in critical area)
            if complaint_data.get('is_critical_location', False):
                score += 0.2
            
            return min(score, 1.0)
            
        except Exception as e:
            logger.error(f"Error in priority calculation: {e}")
            return 0.5

