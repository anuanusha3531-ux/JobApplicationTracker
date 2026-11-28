# Job Application Tracker

A web-based Job Application Tracker developed using Python and Django. This application helps users manage, monitor, and organize their job applications through a personalized dashboard.

## Features

- User registration, login and logout
- Forgot password and password reset
- Add, view, edit and delete job applications
- Personalized dashboard with application statistics
- Application status tracking
- Search applications by company name or job role
- Filter applications by status
- Pagination
- Recent applications overview
- Interactive charts using Chart.js
- Export applications to CSV
- User profile management
- Change password

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Charts:** Chart.js
- **Tools:** Visual Studio Code, Git, GitHub

## Project Structure

```text
JobApplicationTracker/
│
├── applications/
│   ├── migrations/
│   ├── templates/
│   │   └── applications/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd JobApplicationTracker
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```bash
venv\Scripts\activate
```

5. Install Django:

```bash
pip install django
```

6. Apply migrations:

```bash
python manage.py migrate
```

7. Create an administrator account:

```bash
python manage.py createsuperuser
```

8. Start the development server:

```bash
python manage.py runserver
```

9. Open the application:

```text
http://127.0.0.1:8000/
```

## Future Enhancements

- Email notifications for interview updates
- Job application reminders
- Advanced analytics and reports
- Resume management

## Author

Developed as a Python and Django web development project.
## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### My Applications
![My Applications](screenshots/Applications.png)

### Add Application
![Add Application](screenshots/Add_application.png)

### Application Details
![Application Details](screenshots/Application_details.png)