
## Setup Instructions

### 1. Database Configuration
1. Ensure you have **MySQL** running locally (via XAMPP, MySQL Workbench, or natively).
2. Open your MySQL client and execute the provided `schema.sql` file. This will automatically create the `job_tracker` database and all required tables.
3. If your MySQL root user has a password, open `database.py` and modify the `password=''` field to match your configuration.

### 2. Python Environment & Dependencies
1. Open a terminal in the root of the project folder.

2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Running the Application
3. Start the Flask development server:
   ```bash
   python app.py
   ```
4. Open your web browser and navigate to `http://127.0.0.1:8000`.
