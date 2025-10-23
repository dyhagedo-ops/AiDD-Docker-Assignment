import os
import tempfile
import pytest
from DAL import ProjectDAL


def test_dal_add_and_get():
    """Test adding and retrieving projects from database"""
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    try:
        dal = ProjectDAL(db_path=path)
        title = 'Test Project'
        dal.add_project(title, 'Test description', 'img.jpg', 2025, 'Test Category')
        projects = dal.get_all_projects()
        assert any(p['title'] == title for p in projects)
    finally:
        os.remove(path)


def test_dal_update_project():
    """Test updating a project in the database"""
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    try:
        dal = ProjectDAL(db_path=path)
        # Add a project
        project_id = dal.add_project('Original Title', 'Original description', 'img.jpg', 2025, 'Original Category')
        
        # Update the project
        success = dal.update_project(project_id, 'Updated Title', 'Updated description', 'new_img.jpg', 2026, 'New Category')
        assert success
        
        # Verify the update
        project = dal.get_project_by_id(project_id)
        assert project['title'] == 'Updated Title'
        assert project['description'] == 'Updated description'
    finally:
        os.remove(path)


def test_dal_delete_project():
    """Test deleting a project from the database"""
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    try:
        dal = ProjectDAL(db_path=path)
        # Add a project
        project_id = dal.add_project('Test Project', 'Test description', 'img.jpg', 2025, 'Test Category')
        
        # Delete the project
        success = dal.delete_project(project_id)
        assert success
        
        # Verify it's deleted
        project = dal.get_project_by_id(project_id)
        assert project is None
    finally:
        os.remove(path)


def test_dal_search_projects():
    """Test searching for projects"""
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    try:
        dal = ProjectDAL(db_path=path)
        # Add test projects
        dal.add_project('Python Project', 'A Python-based programming project', 'python.jpg', 2025, 'Programming')
        dal.add_project('Java Project', 'A Java-based programming project', 'java.jpg', 2025, 'Programming')
        
        # Search for Python in title
        results = dal.search_projects('Python')
        assert len(results) == 1
        assert results[0]['title'] == 'Python Project'
        
        # Search for programming in description
        results = dal.search_projects('programming')
        assert len(results) == 2
    finally:
        os.remove(path)
