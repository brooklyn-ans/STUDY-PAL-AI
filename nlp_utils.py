import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist
import string

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class StudyTipGenerator:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        
    def generate_tips(self, subject, text):
        """Generate study tips based on subject and content"""
        
        # Extract keywords
        keywords = self.extract_keywords(text)
        
        # Generate tips based on keywords and subject
        tips = []
        
        # Subject-specific tips
        subject_tips = {
            'mathematics': [
                "Practice problems daily to build problem-solving skills.",
                "Create formula sheets for quick reference.",
                "Work through examples step by step.",
                "Try teaching concepts to others to deepen understanding."
            ],
            'physics': [
                "Understand the concepts before memorizing formulas.",
                "Draw diagrams to visualize problems.",
                "Relate physics principles to real-world phenomena.",
                "Practice derivation of important equations."
            ],
            'chemistry': [
                "Memorize periodic table trends and patterns.",
                "Practice balancing chemical equations regularly.",
                "Understand reaction mechanisms, not just memorize them.",
                "Create mind maps for organic chemistry reactions."
            ],
            'biology': [
                "Use diagrams and flowcharts for processes.",
                "Create mnemonics for memorizing classifications.",
                "Relate biological concepts to everyday life.",
                "Review and revise regularly for better retention."
            ],
            'computer science': [
                "Code every day to build programming skills.",
                "Debug code systematically to find errors.",
                "Participate in coding challenges and competitions.",
                "Build projects to apply theoretical knowledge."
            ]
        }
        
        subject_lower = subject.lower()
        if subject_lower in subject_tips:
            tips.extend(subject_tips[subject_lower])
        else:
            # Generic tips
            tips = [
                f"Focus on understanding core {subject} concepts first.",
                f"Create a study schedule specifically for {subject}.",
                f"Use multiple resources to learn {subject}.",
                f"Test yourself regularly on {subject} topics.",
                "Take breaks during long study sessions.",
                "Review material within 24 hours of learning it."
            ]
        
        # Add keyword-based tips
        if keywords:
            top_keywords = keywords[:3]
            tips.append(f"Pay special attention to: {', '.join(top_keywords)}")
        
        return tips[:5]  # Return top 5 tips
    
    def extract_keywords(self, text, num_keywords=5):
        """Extract keywords from text using NLP techniques"""
        
        # Tokenize and clean
        tokens = word_tokenize(text.lower())
        
        # Remove punctuation and stopwords
        tokens = [token for token in tokens 
                 if token not in string.punctuation 
                 and token not in self.stop_words
                 and len(token) > 2]
        
        # Calculate frequency
        fdist = FreqDist(tokens)
        
        # Get top keywords
        keywords = [word for word, freq in fdist.most_common(num_keywords)]
        
        return keywords
    
    def get_study_recommendations(self, subject, study_hours):
        """Get study recommendations based on time available"""
        
        recommendations = []
        
        if study_hours < 3:
            recommendations = [
                "Focus on key concepts only",
                "Use summary notes for quick review",
                "Practice with flashcards"
            ]
        elif study_hours < 7:
            recommendations = [
                "Divide time between theory and practice",
                "Take detailed notes on important topics",
                "Solve practice problems"
            ]
        else:
            recommendations = [
                "Deep dive into complex topics",
                "Work on comprehensive projects",
                "Teach concepts to reinforce learning",
                "Create detailed study guides"
            ]
        
        return recommendations