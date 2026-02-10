# Heritage Knowledge Graph - Project Setup

This is a Django web application for visualizing heritage sites and objects as an interactive knowledge graph.

## Project Information
- **Framework**: Django 4.2+
- **Database**: PostgreSQL
- **Frontend**: HTML5, CSS3, JavaScript with D3.js for graph visualization
- **API**: RESTful API using Django REST Framework
- **Purpose**: Visual presentation of heritage sites and object connections

## Development Setup
1. Install Python 3.9+
2. Create virtual environment: `python -m venv venv`
3. Activate environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Configure PostgreSQL database in `.env` file
6. Run migrations: `python manage.py migrate`
7. Create superuser: `python manage.py createsuperuser`
8. Start development server: `python manage.py runserver`

## Project Structure
- `heritage_kg/` - Main Django project directory
- `sites/` - Django app for heritage sites and objects
- `api/` - REST API endpoints
- `templates/` - HTML templates with knowledge graph visualization
- `static/` - CSS, JavaScript, and static files
- `migrations/` - Database migration files

## Key Features
- Interactive knowledge graph visualization
- Heritage site and object database management
- Relationship mapping between sites and artifacts
- Search and filter functionality
- Admin interface for content management
