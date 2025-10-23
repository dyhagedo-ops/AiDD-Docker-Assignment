import sqlite3
import os
from datetime import datetime

class ProjectDAL:
    def __init__(self, db_path='projects.db'):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Create and return a database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Initialize the database and create the projects table if it doesn't exist"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    image_filename TEXT,
                    year INTEGER,
                    category TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            
            # Check if table is empty and add sample data
            cursor.execute('SELECT COUNT(*) FROM projects')
            if cursor.fetchone()[0] == 0:
                self.insert_sample_data()
    
    def insert_sample_data(self):
        """Insert initial sample projects"""
        sample_projects = [
            {
                'title': 'The Impact of Data Center Growth on Electricity Pricing in Texas',
                'description': 'This project examined how data center expansion influences real-time electricity prices in Texas, using ERCOT spot pricing data and fixed-effects regression methods to analyze energy market trends.',
                'image_filename': 'data-center-project.jpg',
                'year': 2025,
                'category': 'Economic Consulting'
            },
            {
                'title': 'Maintenance and Faulty Output Analysis for Apple Production Lines',
                'description': 'This study estimated the causal effect of machine maintenance on fault rates in manufacturing using regression models in Stata to address endogeneity and panel data biases.',
                'image_filename': 'manufacturing-project.jpg',
                'year': 2025,
                'category': 'Predictive Analytics'
            }
        ]
        
        for project in sample_projects:
            self.add_project(
                project['title'],
                project['description'],
                project['image_filename'],
                project['year'],
                project['category']
            )
    
    def add_project(self, title, description, image_filename=None, year=None, category=None):
        """Add a new project to the database"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO projects (title, description, image_filename, year, category, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (title, description, image_filename, year, category, datetime.now(), datetime.now()))
            conn.commit()
            return cursor.lastrowid
    
    def get_all_projects(self):
        """Retrieve all projects from the database"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, title, description, image_filename, year, category, created_at, updated_at
                FROM projects
                ORDER BY created_at DESC
            ''')
            columns = [description[0] for description in cursor.description]
            projects = []
            for row in cursor.fetchall():
                projects.append(dict(zip(columns, row)))
            return projects
    
    def get_project_by_id(self, project_id):
        """Retrieve a specific project by ID"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, title, description, image_filename, year, category, created_at, updated_at
                FROM projects
                WHERE id = ?
            ''', (project_id,))
            columns = [description[0] for description in cursor.description]
            row = cursor.fetchone()
            if row:
                return dict(zip(columns, row))
            return None
    
    def update_project(self, project_id, title, description, image_filename=None, year=None, category=None):
        """Update an existing project"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE projects
                SET title = ?, description = ?, image_filename = ?, year = ?, category = ?, updated_at = ?
                WHERE id = ?
            ''', (title, description, image_filename, year, category, datetime.now(), project_id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_project(self, project_id):
        """Delete a project from the database"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def search_projects(self, search_term):
        """Search projects by title or description"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, title, description, image_filename, year, category, created_at, updated_at
                FROM projects
                WHERE title LIKE ? OR description LIKE ?
                ORDER BY created_at DESC
            ''', (f'%{search_term}%', f'%{search_term}%'))
            columns = [description[0] for description in cursor.description]
            projects = []
            for row in cursor.fetchall():
                projects.append(dict(zip(columns, row)))
            return projects
