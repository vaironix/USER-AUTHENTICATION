# User Authentication System

A Flask-based web application with user registration, login, and authentication features using MySQL database.

## Project Structure

```
user-auth-system/
├── backend/                 # Flask backend
│   ├── app.py              # Main Flask application
│   ├── config.py           # Database and app configuration
│   ├── database.py         # MySQL connection logic
│   ├── auth/               # Authentication module
│   │   ├── auth_routes.py  # Login, signup, logout routes
│   │   └── auth_service.py # Password hashing and verification
│   ├── models/             # Data models
│   │   └── user_model.py   # User database operations
│   ├── utils/              # Utilities
│   │   └── security.py     # Security helpers (bcrypt)
│   └── requirements.txt    # Python dependencies
├── frontend/               # Frontend templates and assets
│   ├── templates/          # HTML templates
│   │   ├── login.html      # Login page
│   │   ├── signup.html     # Registration page
│   │   └── home.html       # Protected homepage
│   └── static/             # Static files
│       ├── css/            # Stylesheets
│       └── js/             # JavaScript files
├── database/               # Database schema
│   └── schema.sql          # MySQL table definitions
└── README.md
```

## Features

- User registration and login
- Password hashing with bcrypt
- Session management
- Protected routes
- MySQL database integration
- Responsive web interface

## Setup

1. Install dependencies: `pip install -r backend/requirements.txt`
2. Configure database settings in `backend/config.py`
3. Create database schema using `database/schema.sql`
4. Run the application: `python backend/app.py`

## Technologies

- **Backend**: Flask, MySQL, bcrypt
- **Frontend**: HTML, CSS, JavaScript
- **Database**: MySQL