import os
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, send_file
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json
from datetime import datetime
import csv

from models.ml_models import QuizGenerator, ResourceRecommender
from models.dl_models import TextSummarizer, FeedbackGenerator
from models.nlp_utils import StudyTipGenerator

app = Flask(__name__)

# Ensure directories exist
os.makedirs('data', exist_ok=True)
os.makedirs('models', exist_ok=True)
os.makedirs('outputs/schedules', exist_ok=True)
os.makedirs('static', exist_ok=True)
os.makedirs('templates', exist_ok=True)

# Initialize models
quiz_gen = QuizGenerator()
resource_rec = ResourceRecommender()
summarizer = TextSummarizer()
feedback_gen = FeedbackGenerator()
study_tip_gen = StudyTipGenerator()

# Load and prepare data
def initialize_data():
    # Create sample educational texts if not exists
    if not os.path.exists('data/educational_texts.csv'):
        sample_data = {
            'subject': ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'Computer Science'],
            'topic': ['Algebra', 'Mechanics', 'Organic Chemistry', 'Cell Biology', 'Programming'],
            'content': [
                'Algebra is the study of mathematical symbols and rules for manipulating them. It includes solving equations, working with variables, and understanding functions.',
                'Physics deals with matter, energy, and their interactions. Mechanics studies motion and forces acting on objects.',
                'Organic chemistry focuses on carbon compounds and their reactions. It includes hydrocarbons, functional groups, and reaction mechanisms.',
                'Cell biology examines the structure and function of cells. Topics include organelles, cell division, and cellular processes.',
                'Computer science involves programming, algorithms, and data structures. It includes problem-solving and computational thinking.'
            ],
            'difficulty': ['Medium', 'Hard', 'Medium', 'Easy', 'Hard']
        }
        df = pd.DataFrame(sample_data)
        df.to_csv('data/educational_texts.csv', index=False)
    
    # Create user data file if not exists
    if not os.path.exists('data/user_data.json'):
        with open('data/user_data.json', 'w') as f:
            json.dump([], f)

initialize_data()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Get user inputs
    subject = request.form['subject']
    study_hours = float(request.form['hours'])
    study_goal = request.form['goal']
    
    # Load educational texts
    df = pd.read_csv('data/educational_texts.csv')
    
    # Filter for subject
    subject_data = df[df['subject'].str.lower() == subject.lower()]
    if subject_data.empty:
        subject_data = df.sample(n=1)
    
    # Generate study plan
    study_plan = generate_study_plan(subject, study_hours, study_goal)
    
    # Generate quiz
    quiz = quiz_gen.generate_quiz(subject, 5)
    
    # Generate summary of relevant content
    content_to_summarize = subject_data['content'].iloc[0]
    summary = summarizer.summarize(content_to_summarize)
    
    # Generate study tips
    study_tips = study_tip_gen.generate_tips(subject, content_to_summarize)
    
    # Generate motivational feedback
    feedback = feedback_gen.generate_feedback(subject, study_hours)
    
    # Get resource suggestions
    resources = resource_rec.suggest_resources(subject)
    
    # Generate visualization
    viz_path = generate_subject_distribution()
    
    # Save schedule to CSV
    schedule_file = save_schedule(subject, study_hours, study_plan, study_goal)
    
    return render_template('result.html',
                         subject=subject,
                         study_hours=study_hours,
                         study_plan=study_plan,
                         quiz=quiz,
                         summary=summary,
                         study_tips=study_tips,
                         feedback=feedback,
                         resources=resources,
                         viz_path=viz_path,
                         schedule_file=schedule_file)

def generate_study_plan(subject, hours, goal):
    days_per_week = 7
    daily_hours = hours / days_per_week
    
    plan = {
        'subject': subject,
        'goal': goal,
        'daily_schedule': []
    }
    
    topics = {
        'mathematics': ['Algebra Review', 'Calculus Basics', 'Problem Solving', 'Formulas Practice'],
        'physics': ['Laws of Motion', 'Energy Concepts', 'Wave Theory', 'Practical Applications'],
        'chemistry': ['Periodic Table', 'Chemical Bonds', 'Reactions', 'Laboratory Safety'],
        'biology': ['Cell Structure', 'Genetics', 'Ecosystems', 'Human Anatomy'],
        'computer science': ['Programming Basics', 'Data Structures', 'Algorithms', 'Web Development']
    }
    
    subject_lower = subject.lower()
    if subject_lower in topics:
        subject_topics = topics[subject_lower]
    else:
        subject_topics = ['Introduction', 'Core Concepts', 'Advanced Topics', 'Review']
    
    for day in range(1, 8):
        topic_index = (day - 1) % len(subject_topics)
        daily_plan = {
            'day': f'Day {day}',
            'hours': round(daily_hours, 1),
            'topic': subject_topics[topic_index],
            'activities': [
                f'Study {subject_topics[topic_index]}',
                'Take notes',
                'Practice problems',
                'Review previous day'
            ][:3]
        }
        plan['daily_schedule'].append(daily_plan)
    
    return plan

def generate_subject_distribution():
    df = pd.read_csv('data/educational_texts.csv')
    subject_counts = df['subject'].value_counts()
    
    plt.figure(figsize=(8, 6))
    plt.pie(subject_counts.values, labels=subject_counts.index, autopct='%1.1f%%')
    plt.title('Subject Distribution in Study Materials')
    
    # Save plot
    viz_path = 'static/subject_dist.png'
    plt.savefig(viz_path)
    plt.close()
    
    return viz_path

def save_schedule(subject, hours, plan, goal):
    filename = f"outputs/schedules/schedule_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['AI Study Pal - Study Schedule'])
        writer.writerow([f'Subject: {subject}'])
        writer.writerow([f'Total Weekly Hours: {hours}'])
        writer.writerow([f'Goal: {goal}'])
        writer.writerow([])
        writer.writerow(['Day', 'Hours', 'Topic', 'Activities'])
        
        for day in plan['daily_schedule']:
            activities = '; '.join(day['activities'])
            writer.writerow([day['day'], day['hours'], day['topic'], activities])
    
    return filename

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_file(filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)