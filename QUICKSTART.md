# Quick Start Guide

## Run the Application in 3 Steps:

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Step 3: Run Server
```bash
python manage.py runserver
```

Then open your browser to: **http://127.0.0.1:8000/**

## URLs:
- Homepage: http://127.0.0.1:8000/
- Application Form: http://127.0.0.1:8000/form/
- Admin Panel: http://127.0.0.1:8000/admin/
- View Submissions: http://127.0.0.1:8000/submissions/
