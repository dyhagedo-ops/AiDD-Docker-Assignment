# Dylan Hagedorn Portfolio - Flask Web Application with Database Integration

## Assignment 5 - Database Integration with Flask

This Flask web application showcases Dylan Hagedorn's professional portfolio with full database integration, CRUD operations, and responsive design.

## Technologies Used

- **Backend**: Python Flask 2.3.3
- **Database**: SQLite3 with custom Data Access Layer (DAL)
- **Frontend**: HTML5, CSS3, JavaScript
- **Templates**: Jinja2 templating engine
- **Design**: Mobile-first responsive design

## Requirements

- Python 3.7+
- pip (Python package manager)

## Installation and Setup

1. **Navigate to project directory:**
   ```bash
   cd "AiDD - Assignment 5"
   ```

2. **Activate virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Flask application:**
   ```bash
   python app.py
   ```

5. **Access the website:**
   Open your browser and go to: `http://127.0.0.1:5001`

## Assignment Requirements Completed

✅ **DAL.py** - Data Access Layer file with sqlite3 import and database methods  
✅ **projects.db** - SQLite database with projects table  
✅ **Projects Table** - Contains Title, Description, ImageFileName + additional columns  
✅ **Database-driven Projects Page** - Pulls project information from database  
✅ **HTML Table Display** - Shows Title, Description, and actual images  
✅ **Add Projects Form** - Form page to insert new projects into database  
✅ **Delete Functionality** - Ability to remove projects from database  
✅ **Edit Functionality** - Update existing projects (bonus feature)  

## Core Features

### Pages
- **Home Page**: Professional landing page with navigation
- **About Page**: Personal biography with profile photo
- **Resume Page**: Embedded PDF resume (inline display, no downloads)
- **Projects Page**: Database-driven project showcase with images
- **Contact Page**: Working contact form with validation

### Database Operations (CRUD)
- **Create**: Add new projects via form
- **Read**: Display all projects from database  
- **Update**: Edit existing project details
- **Delete**: Remove projects from database

### Responsive Design  
- **Desktop**: Traditional table layout for projects
- **Tablet**: Optimized spacing and sizing
- **Mobile**: Card-based layout with labels and touch-friendly buttons

## Database Schema

### Projects Table
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL, 
    image_filename TEXT,
    year INTEGER,
    category TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Project Structure

```
AiDD - Assignment 5/
├── 📄 README.md               # Project documentation
├── 📄 INSTRUCTIONS.md         # Setup and run instructions  
├── 🐍 app.py                  # Main Flask application
├── 🗃️ DAL.py                  # Data Access Layer (sqlite3)
├── 💾 projects.db             # SQLite database file
├── 📋 requirements.txt        # Python dependencies
├── 📂 static/                 # Static files
│   ├── 🎨 css/
│   │   └── styles.css         # Main stylesheet with responsive design
│   ├── 🖼️ images/             # Images directory
│   │   ├── al28281_A1101228-a.jpg    # Profile photo
│   │   ├── apple-logo.png            # Apple project logo  
│   │   └── ercot-logo.png            # ERCOT project logo
│   └── 📑 pdfs/               # PDF documents
│       ├── Dylan Hagedorn - Resume - MSIS.pdf
│       ├── Economic Consulting Capstone Final (3).pdf
│       └── Capstone Predictive (1).pdf
└── 📂 templates/              # Jinja2 HTML templates
    ├── index.html             # Home page
    ├── about.html             # About page  
    ├── resume.html            # Resume page
    ├── projects.html          # Projects display (database-driven)
    ├── contact.html           # Contact form
    ├── thankyou.html          # Form submission confirmation
    ├── add_project.html       # Add new project form
    └── edit_project.html      # Edit existing project form
```

## Key Features

### Form Validation
- **Client-side**: JavaScript validation for immediate feedback
- **Server-side**: Flask validation with error messaging
- **Fields**: First Name, Last Name, Email (pattern validated), Password (8+ chars)

### Project Management
- **Add Projects**: Form-based project creation with database storage
- **View Projects**: Table display with images, descriptions, and metadata  
- **Edit Projects**: Update existing project information
- **Delete Projects**: Remove projects with confirmation

### Responsive Design
- **Mobile-first**: Optimized for mobile devices
- **Breakpoints**: 768px (mobile), 1024px (tablet), 1024px+ (desktop)
- **Navigation**: Hamburger menu for mobile devices
- **Tables**: Transform to cards on mobile for better usability

## Development Details

- **Debug Mode**: Enabled for development (auto-reload on changes)
- **Host**: 0.0.0.0 (accessible on all network interfaces)  
- **Port**: 5001
- **Database**: SQLite with connection pooling via DAL pattern
- **Security**: Form validation, SQL injection protection

## Student Information

**Name:** Dylan Hagedorn  
**Course:** AiDD - Assignment 5  
**Date:** October 16, 2025  
**Focus:** Database Integration with Flask Web Applications
