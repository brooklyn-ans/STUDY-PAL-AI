import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
import joblib
import os

class QuizGenerator:
    def __init__(self):
        self.vectorizer = CountVectorizer(max_features=100)
        self.classifier = LogisticRegression()
        self.is_trained = False
        
    def generate_quiz(self, subject, num_questions=5):
        """Generate simple quiz questions based on subject"""
        
        quiz_questions = {
            'mathematics': [
                {
                    'question': 'What is 5 + 7?',
                    'options': ['10', '11', '12', '13'],
                    'answer': '12',
                    'difficulty': 'Easy'
                },
                {
                    'question': 'Solve for x: 2x + 5 = 13',
                    'options': ['x=3', 'x=4', 'x=5', 'x=6'],
                    'answer': 'x=4',
                    'difficulty': 'Medium'
                },
                {
                    'question': 'What is the square root of 144?',
                    'options': ['10', '11', '12', '13'],
                    'answer': '12',
                    'difficulty': 'Easy'
                },
                {
                    'question': 'If a triangle has angles 45° and 45°, what is the third angle?',
                    'options': ['45°', '60°', '90°', '100°'],
                    'answer': '90°',
                    'difficulty': 'Medium'
                },
                {
                    'question': 'What is 15% of 200?',
                    'options': ['15', '20', '30', '35'],
                    'answer': '30',
                    'difficulty': 'Medium'
                }
            ],
            'physics': [
                {
                    'question': 'What is the SI unit of force?',
                    'options': ['Watt', 'Newton', 'Joule', 'Pascal'],
                    'answer': 'Newton',
                    'difficulty': 'Easy'
                },
                {
                    'question': 'Which law states that for every action there is an equal and opposite reaction?',
                    'options': ['First Law', 'Second Law', 'Third Law', 'Law of Gravitation'],
                    'answer': 'Third Law',
                    'difficulty': 'Easy'
                },
                {
                    'question': 'What is the acceleration due to gravity on Earth?',
                    'options': ['5.8 m/s²', '9.8 m/s²', '12.8 m/s²', '15.8 m/s²'],
                    'answer': '9.8 m/s²',
                    'difficulty': 'Medium'
                },
                {
                    'question': 'What type of energy does a moving object have?',
                    'options': ['Potential', 'Kinetic', 'Thermal', 'Chemical'],
                    'answer': 'Kinetic',
                    'difficulty': 'Easy'
                },
                {
                    'question': 'What is the speed of light in vacuum?',
                    'options': ['3×10⁶ m/s', '3×10⁷ m/s', '3×10⁸ m/s', '3×10⁹ m/s'],
                    'answer': '3×10⁸ m/s',
                    'difficulty': 'Hard'
                }
            ]
        }
        
        # Default quiz for other subjects
        default_quiz = [
            {
                'question': f'What is the main focus of {subject}?',
                'options': ['Theory', 'Practice', 'Both', 'Neither'],
                'answer': 'Both',
                'difficulty': 'Easy'
            },
            {
                'question': f'Which of these is related to {subject}?',
                'options': ['Concept A', 'Concept B', 'Concept C', 'All of the above'],
                'answer': 'All of the above',
                'difficulty': 'Medium'
            },
            {
                'question': f'How many core principles does {subject} have?',
                'options': ['3', '4', '5', '6'],
                'answer': '4',
                'difficulty': 'Medium'
            },
            {
                'question': f'Is {subject} important for academic growth?',
                'options': ['Yes', 'No', 'Maybe', 'Not sure'],
                'answer': 'Yes',
                'difficulty': 'Easy'
            },
            {
                'question': f'Which skill is most important in {subject}?',
                'options': ['Memory', 'Analysis', 'Creativity', 'All'],
                'answer': 'All',
                'difficulty': 'Medium'
            }
        ]
        
        subject_lower = subject.lower()
        if subject_lower in quiz_questions:
            questions = quiz_questions[subject_lower]
        else:
            questions = default_quiz
        
        # Return requested number of questions
        return questions[:min(num_questions, len(questions))]
    
    def train_difficulty_classifier(self, texts, difficulties):
        """Train logistic regression to classify question difficulty"""
        X = self.vectorizer.fit_transform(texts)
        y = np.array(difficulties)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        self.classifier.fit(X_train, y_train)
        self.is_trained = True
        
        # Evaluate
        y_pred = self.classifier.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        return {'accuracy': accuracy, 'f1_score': f1}


class ResourceRecommender:
    def __init__(self):
        self.kmeans = KMeans(n_clusters=3, random_state=42)
        self.resources = {}
        
    def suggest_resources(self, subject):
        """Suggest study resources based on subject"""
        
        resources_db = {
            'mathematics': [
                {'title': 'Khan Academy - Mathematics', 'type': 'Video Course'},
                {'title': 'Wolfram MathWorld', 'type': 'Reference'},
                {'title': 'Brilliant.org - Math Fundamentals', 'type': 'Interactive'},
                {'title': 'MIT OpenCourseWare - Calculus', 'type': 'Course'}
            ],
            'physics': [
                {'title': 'Physics Classroom', 'type': 'Tutorial'},
                {'title': 'HyperPhysics Concepts', 'type': 'Reference'},
                {'title': 'Feynman Lectures on Physics', 'type': 'Book'},
                {'title': 'PhET Interactive Simulations', 'type': 'Interactive'}
            ],
            'chemistry': [
                {'title': 'Khan Academy - Chemistry', 'type': 'Video Course'},
                {'title': 'Royal Society of Chemistry', 'type': 'Reference'},
                {'title': 'Periodic Table App', 'type': 'Tool'},
                {'title': 'ChemCollective', 'type': 'Labs'}
            ],
            'biology': [
                {'title': 'Khan Academy - Biology', 'type': 'Video Course'},
                {'title': 'NCBI Bookshelf', 'type': 'Reference'},
                {'title': 'BioInteractive', 'type': 'Interactive'},
                {'title': 'Visible Body', 'type': '3D Models'}
            ],
            'computer science': [
                {'title': 'CS50 - Harvard University', 'type': 'Course'},
                {'title': 'GeeksforGeeks', 'type': 'Tutorial'},
                {'title': 'Stack Overflow', 'type': 'Community'},
                {'title': 'GitHub Learning Lab', 'type': 'Interactive'}
            ]
        }
        
        subject_lower = subject.lower()
        if subject_lower in resources_db:
            return resources_db[subject_lower]
        else:
            return [
                {'title': f'Introduction to {subject}', 'type': 'Textbook'},
                {'title': f'{subject} Practice Problems', 'type': 'Workbook'},
                {'title': f'{subject} Study Guide', 'type': 'Guide'},
                {'title': f'{subject} Online Course', 'type': 'Course'}
            ]
    
    def cluster_topics(self, texts):
        """Cluster similar topics using K-means"""
        vectorizer = CountVectorizer(max_features=50)
        X = vectorizer.fit_transform(texts)
        
        self.kmeans.fit(X)
        clusters = self.kmeans.labels_
        
        return clusters