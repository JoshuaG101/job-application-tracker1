from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db
import json

app = Flask(__name__)
app.secret_key = 'super_secret_key' # for flash messages

@app.route('/')
def dashboard():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    # Get basic stats
    stats = {}
    cursor.execute('SELECT COUNT(*) as count FROM companies')
    stats['companies'] = cursor.fetchone()['count']
    
    cursor.execute('SELECT COUNT(*) as count FROM jobs')
    stats['jobs'] = cursor.fetchone()['count']
    
    cursor.execute('SELECT COUNT(*) as count FROM applications')
    stats['applications'] = cursor.fetchone()['count']
    
    cursor.execute('SELECT COUNT(*) as count FROM contacts')
    stats['contacts'] = cursor.fetchone()['count']

    # Get recent applications
    cursor.execute('''
        SELECT a.application_date, j.job_title, c.company_name, a.status
        FROM applications a
        JOIN jobs j ON a.job_id = j.job_id
        JOIN companies c ON j.company_id = c.company_id
        ORDER BY a.application_date DESC
        LIMIT 5
    ''')
    recent_applications = cursor.fetchall()
    
    conn.close()
    return render_template('dashboard.html', stats=stats, recent_applications=recent_applications)

# --- COMPANIES CRUD ---
@app.route('/companies')
def list_companies():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM companies ORDER BY company_name')
    companies = cursor.fetchall()
    conn.close()
    return render_template('companies.html', companies=companies)

@app.route('/companies/add', methods=['GET', 'POST'])
def add_company():
    if request.method == 'POST':
        name = request.form['company_name']
        industry = request.form.get('industry', '')
        website = request.form.get('website', '')
        city = request.form.get('city', '')
        state = request.form.get('state', '')
        notes = request.form.get('notes', '')
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO companies (company_name, industry, website, city, state, notes) VALUES (%s, %s, %s, %s, %s, %s)',
            (name, industry, website, city, state, notes)
        )
        conn.commit()
        conn.close()
        flash('Company added successfully!', 'success')
        return redirect(url_for('list_companies'))
    return render_template('company_form.html')

@app.route('/companies/edit/<int:id>', methods=['GET', 'POST'])
def edit_company(id):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        name = request.form['company_name']
        industry = request.form.get('industry', '')
        website = request.form.get('website', '')
        city = request.form.get('city', '')
        state = request.form.get('state', '')
        notes = request.form.get('notes', '')
        
        cursor.execute(
            'UPDATE companies SET company_name=%s, industry=%s, website=%s, city=%s, state=%s, notes=%s WHERE company_id=%s',
            (name, industry, website, city, state, notes, id)
        )
        conn.commit()
        conn.close()
        flash('Company updated successfully!', 'success')
        return redirect(url_for('list_companies'))
        
    cursor.execute('SELECT * FROM companies WHERE company_id=%s', (id,))
    company = cursor.fetchone()
    conn.close()
    return render_template('company_form.html', company=company)

@app.route('/companies/delete/<int:id>', methods=['POST'])
def delete_company(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM companies WHERE company_id=%s', (id,))
    conn.commit()
    conn.close()
    flash('Company deleted successfully!', 'success')
    return redirect(url_for('list_companies'))

# --- JOBS CRUD ---
@app.route('/jobs')
def list_jobs():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT j.*, c.company_name 
        FROM jobs j 
        LEFT JOIN companies c ON j.company_id = c.company_id
        ORDER BY j.date_posted DESC
    ''')
    jobs = cursor.fetchall()
    conn.close()
    return render_template('jobs.html', jobs=jobs)

@app.route('/jobs/add', methods=['GET', 'POST'])
def add_job():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        company_id = request.form['company_id']
        title = request.form['job_title']
        job_type = request.form.get('job_type') or None
        salary_min = request.form.get('salary_min') or None
        salary_max = request.form.get('salary_max') or None
        url = request.form.get('job_url', '')
        date_posted = request.form.get('date_posted') or None
        
        # Parse skills to JSON array
        skills_raw = request.form.get('requirements', '')
        skills_list = [s.strip().lower() for s in skills_raw.split(',') if s.strip()]
        req_json = json.dumps(skills_list)
        
        cursor.execute(
            'INSERT INTO jobs (company_id, job_title, job_type, salary_min, salary_max, job_url, date_posted, requirements) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)',
            (company_id, title, job_type, salary_min, salary_max, url, date_posted, req_json)
        )
        conn.commit()
        conn.close()
        flash('Job added successfully!', 'success')
        return redirect(url_for('list_jobs'))
        
    cursor.execute('SELECT company_id, company_name FROM companies ORDER BY company_name')
    companies = cursor.fetchall()
    conn.close()
    return render_template('job_form.html', companies=companies)

@app.route('/jobs/edit/<int:id>', methods=['GET', 'POST'])
def edit_job(id):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        company_id = request.form['company_id']
        title = request.form['job_title']
        job_type = request.form.get('job_type') or None
        salary_min = request.form.get('salary_min') or None
        salary_max = request.form.get('salary_max') or None
        url = request.form.get('job_url', '')
        date_posted = request.form.get('date_posted') or None
        
        skills_raw = request.form.get('requirements', '')
        skills_list = [s.strip().lower() for s in skills_raw.split(',') if s.strip()]
        req_json = json.dumps(skills_list)
        
        cursor.execute(
            'UPDATE jobs SET company_id=%s, job_title=%s, job_type=%s, salary_min=%s, salary_max=%s, job_url=%s, date_posted=%s, requirements=%s WHERE job_id=%s',
            (company_id, title, job_type, salary_min, salary_max, url, date_posted, req_json, id)
        )
        conn.commit()
        conn.close()
        flash('Job updated successfully!', 'success')
        return redirect(url_for('list_jobs'))

    cursor.execute('SELECT * FROM jobs WHERE job_id=%s', (id,))
    job = cursor.fetchone()
    # Format requirements for display
    reqs = json.loads(job['requirements']) if job and job['requirements'] else []
    job['requirements_str'] = ", ".join(reqs)
    
    cursor.execute('SELECT company_id, company_name FROM companies ORDER BY company_name')
    companies = cursor.fetchall()
    conn.close()
    return render_template('job_form.html', job=job, companies=companies)

@app.route('/jobs/delete/<int:id>', methods=['POST'])
def delete_job(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM jobs WHERE job_id=%s', (id,))
    conn.commit()
    conn.close()
    flash('Job deleted successfully!', 'success')
    return redirect(url_for('list_jobs'))

# --- APPLICATIONS CRUD ---
@app.route('/applications')
def list_applications():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT a.*, j.job_title, c.company_name 
        FROM applications a
        JOIN jobs j ON a.job_id = j.job_id
        JOIN companies c ON j.company_id = c.company_id
        ORDER BY a.application_date DESC
    ''')
    applications = cursor.fetchall()
    conn.close()
    return render_template('applications.html', applications=applications)

@app.route('/applications/add', methods=['GET', 'POST'])
def add_application():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        job_id = request.form['job_id']
        app_date = request.form['application_date']
        status = request.form['status']
        resume_ver = request.form.get('resume_version', '')
        cover_letter = 1 if request.form.get('cover_letter_sent') == 'on' else 0
        
        cursor.execute(
            'INSERT INTO applications (job_id, application_date, status, resume_version, cover_letter_sent) VALUES (%s, %s, %s, %s, %s)',
            (job_id, app_date, status, resume_ver, cover_letter)
        )
        conn.commit()
        conn.close()
        flash('Application added successfully!', 'success')
        return redirect(url_for('list_applications'))
        
    cursor.execute('''
        SELECT j.job_id, j.job_title, c.company_name 
        FROM jobs j JOIN companies c ON j.company_id = c.company_id
        ORDER BY c.company_name, j.job_title
    ''')
    jobs = cursor.fetchall()
    conn.close()
    return render_template('application_form.html', jobs=jobs)

@app.route('/applications/edit/<int:id>', methods=['GET', 'POST'])
def edit_application(id):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        job_id = request.form['job_id']
        app_date = request.form['application_date']
        status = request.form['status']
        resume_ver = request.form.get('resume_version', '')
        cover_letter = 1 if request.form.get('cover_letter_sent') == 'on' else 0
        
        cursor.execute(
            'UPDATE applications SET job_id=%s, application_date=%s, status=%s, resume_version=%s, cover_letter_sent=%s WHERE application_id=%s',
            (job_id, app_date, status, resume_ver, cover_letter, id)
        )
        conn.commit()
        conn.close()
        flash('Application updated successfully!', 'success')
        return redirect(url_for('list_applications'))
        
    cursor.execute('SELECT * FROM applications WHERE application_id=%s', (id,))
    application = cursor.fetchone()
    
    cursor.execute('''
        SELECT j.job_id, j.job_title, c.company_name 
        FROM jobs j JOIN companies c ON j.company_id = c.company_id
        ORDER BY c.company_name, j.job_title
    ''')
    jobs = cursor.fetchall()
    conn.close()
    return render_template('application_form.html', application=application, jobs=jobs)

@app.route('/applications/delete/<int:id>', methods=['POST'])
def delete_application(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM applications WHERE application_id=%s', (id,))
    conn.commit()
    conn.close()
    flash('Application deleted successfully!', 'success')
    return redirect(url_for('list_applications'))

# --- CONTACTS CRUD ---
@app.route('/contacts')
def list_contacts():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT ct.*, c.company_name 
        FROM contacts ct
        LEFT JOIN companies c ON ct.company_id = c.company_id
        ORDER BY ct.contact_name
    ''')
    contacts = cursor.fetchall()
    conn.close()
    return render_template('contacts.html', contacts=contacts)

@app.route('/contacts/add', methods=['GET', 'POST'])
def add_contact():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        company_id = request.form.get('company_id') or None
        name = request.form['contact_name']
        title = request.form.get('title', '')
        email = request.form.get('email', '')
        phone = request.form.get('phone', '')
        linkedin = request.form.get('linkedin_url', '')
        notes = request.form.get('notes', '')
        
        cursor.execute(
            'INSERT INTO contacts (company_id, contact_name, title, email, phone, linkedin_url, notes) VALUES (%s, %s, %s, %s, %s, %s, %s)',
            (company_id, name, title, email, phone, linkedin, notes)
        )
        conn.commit()
        conn.close()
        flash('Contact added successfully!', 'success')
        return redirect(url_for('list_contacts'))
        
    cursor.execute('SELECT company_id, company_name FROM companies ORDER BY company_name')
    companies = cursor.fetchall()
    conn.close()
    return render_template('contact_form.html', companies=companies)

@app.route('/contacts/edit/<int:id>', methods=['GET', 'POST'])
def edit_contact(id):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        company_id = request.form.get('company_id') or None
        name = request.form['contact_name']
        title = request.form.get('title', '')
        email = request.form.get('email', '')
        phone = request.form.get('phone', '')
        linkedin = request.form.get('linkedin_url', '')
        notes = request.form.get('notes', '')
        
        cursor.execute(
            'UPDATE contacts SET company_id=%s, contact_name=%s, title=%s, email=%s, phone=%s, linkedin_url=%s, notes=%s WHERE contact_id=%s',
            (company_id, name, title, email, phone, linkedin, notes, id)
        )
        conn.commit()
        conn.close()
        flash('Contact updated successfully!', 'success')
        return redirect(url_for('list_contacts'))

    cursor.execute('SELECT * FROM contacts WHERE contact_id=%s', (id,))
    contact = cursor.fetchone()
    
    cursor.execute('SELECT company_id, company_name FROM companies ORDER BY company_name')
    companies = cursor.fetchall()
    conn.close()
    return render_template('contact_form.html', contact=contact, companies=companies)

@app.route('/contacts/delete/<int:id>', methods=['POST'])
def delete_contact(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM contacts WHERE contact_id=%s', (id,))
    conn.commit()
    conn.close()
    flash('Contact deleted successfully!', 'success')
    return redirect(url_for('list_contacts'))

# --- JOB MATCHING ---
@app.route('/match', methods=['GET', 'POST'])
def job_match():
    matches = []
    user_skills_str = ''
    if request.method == 'POST':
        user_skills_str = request.form.get('skills', '')
        user_skills = set(s.strip().lower() for s in user_skills_str.split(',') if s.strip())
        
        if user_skills:
            conn = get_db()
            cursor = conn.cursor(dictionary=True)
            cursor.execute('''
                SELECT j.job_id, j.job_title, c.company_name, j.requirements 
                FROM jobs j
                JOIN companies c ON j.company_id = c.company_id
                WHERE j.requirements IS NOT NULL
            ''')
            jobs = cursor.fetchall()
            conn.close()
            
            for job in jobs:
                reqs_jsonStr = job['requirements']
                if reqs_jsonStr:
                    try:
                        req_skills = json.loads(reqs_jsonStr)
                        req_skills_set = set(req_skills)
                        if req_skills_set:
                            matched = user_skills.intersection(req_skills_set)
                            match_percent = int((len(matched) / len(req_skills_set)) * 100)
                            missing = req_skills_set - user_skills
                            matches.append({
                                'job': job,
                                'match_percent': match_percent,
                                'matched_count': len(matched),
                                'total_req': len(req_skills_set),
                                'missing': list(missing),
                                'matched': list(matched)
                            })
                    except:
                        pass
            
            # Sort by match percentage descending
            matches.sort(key=lambda x: x['match_percent'], reverse=True)
            
    return render_template('job_match.html', matches=matches, user_skills=user_skills_str)

if __name__ == '__main__':
    app.run(debug=True, port=8000)