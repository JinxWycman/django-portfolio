# 🧑‍💻 Django Portfolio

A personal portfolio website built with **Django**. Projects are stored in the database and managed through the Django admin, so you can add new work without touching the code.

## Features

- **Project list** on the home page, with featured projects shown first, then newest first
- **Project model** with title, auto-generated slug, description, image, repository link, live demo link, tags and a "featured" flag
- **Django admin** for adding and editing projects
- **Contact form** (name, email, message) that sends an email, with a thank-you page *(view and templates are in place; see the roadmap)*

## Tech stack

Python · Django 5.2 · SQLite · HTML / CSS (Django templates)

## Project structure

```
django-portfolio/
├── manage.py
├── mysite/                project settings and root URLs
├── portfolio/             app: Project model, views, forms, admin, URLs
│   └── templates/portfolio/   contact and contact_success pages
├── templates/             base.html and portfolio/index.html
└── staticfiles/           collected static files (Django admin)
```

## Getting started

```bash
git clone https://github.com/JinxWycman/django-portfolio.git
cd django-portfolio

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install "django>=5.2,<6" pillow

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/ (sign in and add your projects)

`pillow` is needed for the project image field.

## Email

Emails are printed to the console in development (`EMAIL_BACKEND` is the console backend). For real emails, set an SMTP backend in `mysite/settings.py` and put your own address in `portfolio/views.py`, where it currently says `your_email@example.com`.

## Deployment checklist

- Move `SECRET_KEY` to an environment variable and generate a new one
- Set `DEBUG = False` and fill in `ALLOWED_HOSTS`
- Run `python manage.py collectstatic`

## Roadmap

- [ ] Add the `portfolio/detail.html` template for single project pages
- [ ] Add URL routes for the contact form
- [ ] Add a `requirements.txt`

## Author

[JinxWycman](https://github.com/JinxWycman)
