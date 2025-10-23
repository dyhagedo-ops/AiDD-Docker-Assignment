from flask import Flask, render_template, request, redirect, url_for, flash
import os
from DAL import ProjectDAL

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

# Initialize the database access layer
project_dal = ProjectDAL()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    all_projects = project_dal.get_all_projects()
    return render_template('projects.html', projects=all_projects)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    # Get form data
    fname = request.form.get('fname')
    lname = request.form.get('lname')
    email = request.form.get('email')
    password = request.form.get('password')
    confirm = request.form.get('confirm')
    
    # Basic server-side validation
    if not all([fname, lname, email, password, confirm]):
        flash('All fields are required.')
        return redirect(url_for('contact'))
    
    if len(password) < 8:
        flash('Password must be at least 8 characters long.')
        return redirect(url_for('contact'))
    
    if password != confirm:
        flash('Passwords do not match.')
        return redirect(url_for('contact'))
    
    # Here you could save the form data to a database
    # For now, we'll just redirect to thank you page
    flash('Form submitted successfully!')
    return render_template('thankyou.html', fname=fname, lname=lname)

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

@app.route('/add_project')
def add_project():
    return render_template('add_project.html')

@app.route('/submit_project', methods=['POST'])
def submit_project():
    title = request.form.get('title')
    description = request.form.get('description')
    image_filename = request.form.get('image_filename')
    year = request.form.get('year')
    category = request.form.get('category')
    
    # Basic validation
    if not title or not description:
        flash('Title and description are required.')
        return redirect(url_for('add_project'))
    
    try:
        year = int(year) if year else None
    except ValueError:
        year = None
    
    # Add project to database
    project_dal.add_project(title, description, image_filename, year, category)
    flash('Project added successfully!')
    return redirect(url_for('projects'))

@app.route('/delete_project/<int:project_id>')
def delete_project(project_id):
    if project_dal.delete_project(project_id):
        flash('Project deleted successfully!')
    else:
        flash('Error deleting project.')
    return redirect(url_for('projects'))

@app.route('/edit_project/<int:project_id>')
def edit_project(project_id):
    project = project_dal.get_project_by_id(project_id)
    if not project:
        flash('Project not found.')
        return redirect(url_for('projects'))
    return render_template('edit_project.html', project=project)

@app.route('/update_project/<int:project_id>', methods=['POST'])
def update_project(project_id):
    title = request.form.get('title')
    description = request.form.get('description')
    image_filename = request.form.get('image_filename')
    year = request.form.get('year')
    category = request.form.get('category')
    
    if not title or not description:
        flash('Title and description are required.')
        return redirect(url_for('edit_project', project_id=project_id))
    
    try:
        year = int(year) if year else None
    except ValueError:
        year = None
    
    if project_dal.update_project(project_id, title, description, image_filename, year, category):
        flash('Project updated successfully!')
    else:
        flash('Error updating project.')
    
    return redirect(url_for('projects'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
