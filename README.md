# Community Newsletter CMS

A Django-powered community newsletter platform designed to help communities publish, discover, and interact with stories and news.

---

## Features

- User registration, login, and logout
- User profiles with profile and cover photos
- Personalized user dashboard
- Profile editing and account management
- Create and publish newsletters
- Browse and explore published newsletters
- Newsletter categories
- Search functionality
- Like and comment on published newsletters
- Save/bookmark newsletters
- Notifications for user interactions
- Account settings
- Light and dark mode
- Django admin dashboard for content management
- Responsive user interface

---

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Django 6.1
- **Database:** SQLite for development / PostgreSQL for production
- **Authentication:** Django Authentication System
- **Template Engine:** Django Templates
- **Production Server:** Gunicorn
- **Static Files:** WhiteNoise
- **Database Configuration:** dj-database-url

---

## Project Structure

```text
Community Newsletter CMS/
├── accounts/
├── interactions/
├── newsletter/
├── notifications/
├── CMS/
├── templates/
├── static/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.12 or a compatible Python version
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/EniThesage/community-newsletter.git
cd community-newsletter
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv env
env\Scripts\activate
```

**macOS/Linux:**

```bash
python -m venv env
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add the required configuration:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=your-database-url
```

For local development, configure `DATABASE_URL` according to the database you are using.

> **Security:** Never commit your `.env` file, secret keys, database credentials, or other sensitive information to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

Create an administrator account for the Django admin panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter your username, email address, and password.

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

**Application:**  
http://127.0.0.1:8000/

---

## Admin Panel

The Django admin panel is available at:

http://127.0.0.1:8000/admin/

Log in using the superuser credentials created during setup.

The admin panel can be used to manage application data and content, including newsletters, categories, users, and other registered models.

---

## Deployment

The application is configured for production deployment using:

- **Render** for application hosting
- **Gunicorn** as the production WSGI server
- **PostgreSQL** as the production database
- **WhiteNoise** for serving static files
- Environment variables for sensitive configuration

Before deploying, make sure that:

- Production environment variables are configured.
- `DEBUG` is disabled.
- The production database is configured.
- Static files are collected with `collectstatic`.
- Sensitive credentials are not committed to the repository.

---

## Project link
https://community-newsletter.onrender.com/


## Static Files

Static assets are stored in the project's `static/` directory.

For production, Django collects static files into the configured `STATIC_ROOT` directory:

```bash
python manage.py collectstatic --no-input
```

**WhiteNoise** is used to serve the collected static files in production.

---

## Authentication and User Accounts

The platform provides authentication features including:

- User registration
- Login
- Logout
- Profile management
- Profile picture uploads
- Cover photo uploads
- Account settings

Authenticated users can manage their personal information and interact with published newsletter content.

---

## Newsletter Interactions

Users can interact with published newsletters through features such as:

- Likes
- Comments
- Bookmarks
- Notifications

These features are designed to encourage community participation and make the newsletter platform more interactive.

---

## Development

To make changes to the project:

### 1. Create a new branch

```bash
git checkout -b feature/your-feature-name
```

### 2. Make and test your changes

Implement your changes and test the application locally.

### 3. Apply migrations

If you have changed any models:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Check the project

```bash
python manage.py check
```

### 5. Commit your changes

```bash
git add .
git commit -m "Describe your changes"
```

### 6. Push your branch

```bash
git push origin feature/your-feature-name
```

### 7. Open a pull request

Create a pull request on GitHub to merge your changes into the main branch.

---

## Security

For production deployments:

- Keep `SECRET_KEY` private.
- Never commit `.env` files.
- Never expose database credentials.
- Set `DEBUG=False`.
- Configure `ALLOWED_HOSTS` for the production domain.
- Use a secure production database.
- Keep dependencies updated.

---

## Project Purpose

Community Newsletter CMS provides a centralized platform for communities to publish important news, share stories, and encourage meaningful interaction between members.

The project combines content management with social interaction features, giving community members a simple way to stay informed and participate in conversations around published content.

---

## License

This project was developed as a **3MTT Capstone Project** by **Asike Chinwe Sandra**.