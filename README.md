# LFE Questionnaire 2025 - Digital Application System

A comprehensive Django web application that digitizes the LFE Questionnaire form, eliminating the need for hardcopy submissions. Users can fill out the form online and download a professionally formatted PDF of their submission.

## Features

- ✅ **Digital Form Submission** - No hardcopy needed, fill everything online
- ✅ **Professional PDF Generation** - Download completed questionnaire as PDF
- ✅ **Database Storage** - All submissions are securely saved
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile
- ✅ **Admin Panel** - Manage submissions through Django admin
- ✅ **Modern UI** - Clean and user-friendly interface

## Technology Stack

- **Backend:** Django 5.0.1
- **Frontend:** HTML5, CSS3
- **PDF Generation:** ReportLab
- **Database:** SQLite (default, can be changed to PostgreSQL/MySQL)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd c:\Users\Fayshal\lfe
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create your admin account.

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Access the application:**
   - Main website: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### For Applicants

1. Visit the homepage at http://127.0.0.1:8000/
2. Click "Start Application" or "Apply Now"
3. Fill out all required fields in the questionnaire form
4. Submit the form
5. Download your completed questionnaire as a PDF

### For Administrators

1. Access the admin panel at http://127.0.0.1:8000/admin/
2. Log in with your superuser credentials
3. View, edit, or delete submissions
4. Export data as needed

## Project Structure

```
lfe/
├── lfe_project/          # Django project settings
│   ├── settings.py       # Project configuration
│   ├── urls.py          # Main URL routing
│   └── wsgi.py          # WSGI configuration
├── questionnaire/        # Main application
│   ├── models.py        # Database models
│   ├── views.py         # View logic
│   ├── forms.py         # Form definitions
│   ├── urls.py          # App URL routing
│   ├── admin.py         # Admin configuration
│   ├── utils.py         # PDF generation utility
│   └── templates/       # HTML templates
├── static/              # Static files (CSS, JS)
│   └── css/
│       └── style.css    # Main stylesheet
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies
```

## Features Breakdown

### Personal Information
- Full name, date of birth, gender
- Nationality, email, phone, address

### Educational Background
- Highest education level
- Institution name and graduation year
- Field of study

### Professional Information
- Current occupation and organization
- Years of experience and job title

### LFE Program Details
- Program of interest
- Preferred start date
- Funding source

### Motivation & Goals
- Reasons for joining the program
- Career goals and expectations

### Skills & Competencies
- Technical skills
- Soft skills
- Languages spoken

### Additional Information
- References (optional)
- Additional comments (optional)

## PDF Generation

The system automatically generates a professionally formatted PDF containing:
- All submitted information
- Submission ID and timestamp
- Organized sections with clear formatting
- Professional layout suitable for printing or digital submission

## Database Schema

The application uses a single main model `LFEQuestionnaire` with the following fields:
- Personal details (name, DOB, contact info)
- Educational background
- Professional experience
- Program preferences
- Motivation statements
- Skills and competencies
- Additional information
- Timestamp fields (created_at, updated_at)

## Customization

### Changing Colors/Styling
Edit `static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #2563eb;
    --secondary-color: #64748b;
    /* ... other colors ... */
}
```

### Adding New Fields
1. Add field to `questionnaire/models.py`
2. Update `questionnaire/forms.py`
3. Run migrations: `python manage.py makemigrations && python manage.py migrate`
4. Update templates and PDF generator

## Production Deployment

Before deploying to production:

1. **Change SECRET_KEY** in `settings.py`
2. **Set DEBUG = False** in `settings.py`
3. **Configure ALLOWED_HOSTS** with your domain
4. **Set up a production database** (PostgreSQL recommended)
5. **Configure static files serving**
6. **Use a production server** (Gunicorn + Nginx)
7. **Enable HTTPS**

## Troubleshooting

### Common Issues

**Import Error - Django not found:**
```bash
pip install -r requirements.txt
```

**Database errors:**
```bash
python manage.py migrate --run-syncdb
```

**Static files not loading:**
```bash
python manage.py collectstatic
```

**PDF not generating:**
Ensure reportlab is installed:
```bash
pip install reportlab
```

## Support

For issues or questions, please refer to:
- Django documentation: https://docs.djangoproject.com/
- ReportLab documentation: https://www.reportlab.com/docs/

## License

This project is created for LFE Questionnaire 2025 purposes.

## Version

Version 1.0.0 - January 2026
