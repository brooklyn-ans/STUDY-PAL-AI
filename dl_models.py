import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import os

class TextSummarizer:
    def __init__(self):
        self.model = self.build_model()
        
    def build_model(self):
        """Build a simple neural network for summarization"""
        model = keras.Sequential([
            layers.Dense(128, activation='relu', input_shape=(100,)),
            layers.Dropout(0.2),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(32, activation='relu'),
            layers.Dense(20, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def summarize(self, text, max_length=50):
        """Generate a summary of the input text"""
        
        # Simple extractive summarization for demo
        sentences = text.split('. ')
        
        if len(sentences) <= 2:
            return text
        
        # Take first and last sentence for summary
        if len(sentences) >= 3:
            summary = sentences[0] + '. ' + sentences[-2] + '.'
        else:
            summary = sentences[0] + '.'
        
        # Truncate to max_length
        if len(summary) > max_length:
            summary = summary[:max_length] + '...'
        
        return summary


class FeedbackGenerator:
    def __init__(self):
        self.feedback_templates = {
            'positive': [
                "Great work on {subject}! Keep up the excellent progress!",
                "You're doing amazing with {subject}! Your dedication is inspiring!",
                "Excellent progress in {subject}! You're mastering the concepts!",
                "Fantastic job with {subject}! Your hard work is paying off!",
                "You're making remarkable progress in {subject}! Keep going!"
            ],
            'encouraging': [
                "Good effort on {subject}! Every study session brings you closer to your goal!",
                "Nice work studying {subject} for {hours} hours! Consistency is key!",
                "You're building strong foundations in {subject}! Well done!",
                "Keep up the good work with {subject}! You're on the right track!",
                "Your dedication to {subject} is admirable! Stay motivated!"
            ],
            'motivational': [
                "You've got this, {subject} master! Keep pushing forward!",
                "Success in {subject} comes from consistent effort - and you're doing great!",
                "Your study habits for {subject} are building a bright future!",
                "Every hour studying {subject} makes you stronger! Keep it up!",
                "You're becoming an expert in {subject}! Your efforts will pay off!"
            ]
        }
        
    def generate_feedback(self, subject, hours):
        """Generate motivational feedback based on subject and study hours"""
        import random
        
        # Select feedback category based on hours
        if hours >= 10:
            category = 'positive'
        elif hours >= 5:
            category = 'encouraging'
        else:
            category = 'motivational'
        
        template = random.choice(self.feedback_templates[category])
        
        # Customize feedback
        if hours > 0:
            feedback = template.format(subject=subject, hours=hours)
        else:
            feedback = template.format(subject=subject, hours='your')
        
        # Add a personalized tip
        tips = [
            " Remember to take short breaks!",
            " Try explaining concepts to someone else to reinforce learning.",
            " Practice problems are key to mastering any subject!",
            " Create summary notes after each study session.",
            " Review previous material regularly for better retention."
        ]
        
        feedback += random.choice(tips)
        
        return feedback