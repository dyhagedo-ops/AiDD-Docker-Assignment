import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_index(client):
    """Test the home page loads correctly"""
    rv = client.get('/')
    assert rv.status_code == 200


def test_about_page(client):
    """Test the about page loads correctly"""
    rv = client.get('/about')
    assert rv.status_code == 200


def test_resume_page(client):
    """Test the resume page loads correctly"""
    rv = client.get('/resume')
    assert rv.status_code == 200


def test_projects_page(client):
    """Test the projects page loads correctly"""
    rv = client.get('/projects')
    assert rv.status_code == 200


def test_contact_page(client):
    """Test the contact page loads correctly"""
    rv = client.get('/contact')
    assert rv.status_code == 200


def test_add_project_page(client):
    """Test the add project page loads correctly"""
    rv = client.get('/add_project')
    assert rv.status_code == 200
    assert b'Add New Project' in rv.data


def test_submit_contact_form_validation(client):
    """Test contact form validation"""
    # Test with missing fields
    rv = client.post('/submit_contact', data={
        'fname': '',
        'lname': 'Test',
        'email': 'test@example.com',
        'password': 'testpass123',
        'confirm': 'testpass123'
    })
    assert rv.status_code == 302  # Redirect back to contact page


def test_submit_project_form_validation(client):
    """Test project form validation"""
    # Test with missing required fields
    rv = client.post('/submit_project', data={
        'title': '',
        'description': 'Test description',
        'year': '2025',
        'category': 'Test'
    })
    assert rv.status_code == 302  # Redirect back to add_project page
