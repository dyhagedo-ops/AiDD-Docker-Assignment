# Dylan Hagedorn - Flask Portfolio Website

## Assignment 5 - Database Integration with Flask

### How to Run the Application

1. **Navigate to the project directory:**
   ```bash
   cd "AiDD - Assignment 5"
   ```

2. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies (if needed):**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Flask application:**
   ```bash
   python app.py
   ```

5. **Access the website:**
   - Open your browser and go to: http://127.0.0.1:5001

### Project Features

- **Home Page** - Professional landing page
- **About Page** - Profile photo and biography
- **Resume Page** - PDF resume display (inline, no downloads)
- **Projects Page** - Database-driven projects with images
- **Contact Page** - Working contact form with validation
- **Project Management** - Add, edit, and delete projects

### Assignment Requirements Completed

✅ **DAL.py** - Data Access Layer with sqlite3 integration  
✅ **projects.db** - SQLite database with projects table  
✅ **Projects Table** - Title, Description, ImageFileName + additional columns  
✅ **Database-driven Projects Page** - Displays projects from database  
✅ **HTML Table Display** - Shows Title, Description, and Images  
✅ **Add Projects Form** - Form to insert new projects  
✅ **Delete Functionality** - Ability to remove projects  
✅ **Mobile Responsive** - Works on all device sizes  

### Database Schema

The `projects` table contains:
- id (Primary Key)
- title (Text, Required)
- description (Text, Required) 
- image_filename (Text, Optional)
- year (Integer, Optional)
- category (Text, Optional)
- created_at (Timestamp)
- updated_at (Timestamp)

### Technologies Used

- **Backend:** Python Flask 2.3.3
- **Database:** SQLite3 with custom DAL
- **Frontend:** HTML5, CSS3, JavaScript
- **Responsive:** Mobile-first design
- **Templates:** Jinja2 templating

### Project Structure

```
├── app.py                 # Main Flask application
├── DAL.py                 # Database Access Layer
├── projects.db            # SQLite database
├── requirements.txt       # Python dependencies
├── static/
│   ├── css/
│   │   └── styles.css     # Main stylesheet
│   ├── images/            # Profile and project images
│   └── pdfs/              # Resume and project PDFs
└── templates/             # HTML templates
    ├── index.html
    ├── about.html
    ├── resume.html
    ├── projects.html
    ├── contact.html
    ├── add_project.html
    ├── edit_project.html
    └── thankyou.html
```

---
**Student:** Dylan Hagedorn  
**Course:** AiDD - Assignment 5  
**Date:** October 16, 2025
