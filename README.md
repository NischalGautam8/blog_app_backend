# Blog Project Backend

This is a Django-based backend for a blog application, providing API endpoints for user authentication, blog post management (CRUD operations), and paginated listing of blog posts.

## Features

- User authentication (signup, login with JWT)
- CRUD operations for blog posts (create, retrieve, update, delete)
- Paginated listing of blog posts
- CORS enabled for frontend integration (specifically for `http://localhost:3000`)
- Request logging middleware

## Setup

Follow these steps to set up and run the project locally:

### 1. Clone the repository

```bash
git clone https://github.com/NischalGautam8/blog_app_backend.git
cd blog_app_backend
```

### 2. Create a virtual environment and activate it

```bash
python -m venv venv
# On Windows
.\venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional, for Django Admin)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

The server will typically run on `http://127.0.0.1:8000/`.

## API Endpoints

The following are the main API endpoints provided by this backend:

- `/api/signup/`: User registration (POST)
- `/api/login/`: User login (POST)
- `/api/posts/`: List all blog posts (GET, supports pagination with `?page=&page_size=`), Create new blog post (POST, requires authentication)
- `/api/posts/<int:blog_id>/`: Retrieve, Update (PUT), or Delete (DELETE) a specific blog post (PUT/DELETE require authentication)

## JWT Configuration

The JWT secret key and token expiration delta are configured in `blogproject/settings.py`. You can modify these values as needed.

## CORS Configuration

CORS is configured to allow requests from `http://localhost:3000`. If your frontend is hosted on a different origin, you will need to update the `CORS_ALLOWED_ORIGINS` setting in `blogproject/settings.py`.

## Logging

Request logs are saved to `request.log` in the project root directory.
