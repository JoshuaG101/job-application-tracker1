# Job Application Tracker

A full-stack database web application built to intelligently track job applications, monitor company contacts, and automatically match your skills to saved job descriptions using a custom matching algorithm.

Built with Python (Flask), MySQL, and modern Vanilla HTML/CSS.

## Features
- **Dashboard Overview**: View statistics on saved companies, jobs, applications, and network contacts.
- **Full CRUD Support**: Manage 4 primary entities, complete with relational database ties (foreign cascading).
- **Skill Matching Engine**: Enter your real-world skills to compare them against the required skills of your saved jobs to get a dynamic Match Percentage.
- **Premium User Interface**: Features a custom dark-mode design system with gradients, responsive layouts, and interactive components.

## Setup Instructions

### 1. Database Configuration
1. Ensure you have **MySQL** running locally (via XAMPP, MySQL Workbench, or natively).
2. Open your MySQL client and execute the provided `schema.sql` file. This will automatically create the `job_tracker` database and all required tables.
3. If your MySQL root user has a password, open `database.py` and modify the `password=''` field to match your configuration.

### 2. Python Environment & Dependencies
1. Open a terminal in the root of the project folder.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Running the Application
4. Start the Flask development server:
   ```bash
   python app.py
   ```
5. Open your web browser and navigate to `http://127.0.0.1:8000`.

## Directory Overview
- `app.py`: Main Flask application handling routes and the Job Match logic.
- `database.py`: Database connection wrapper.
- `schema.sql`: Database table schemas.
- `requirements.txt`: Python package dependencies.
- `templates/`: HTML Jinja2 templates for the frontend views.
- `static/style.css`: Premium CSS styling.
- `AI_USAGE.md`: Documentation of GenAI usage in this project.
