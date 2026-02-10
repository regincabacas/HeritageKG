# Heritage Knowledge Graph

A Django web application for visualizing heritage sites and objects as an interactive knowledge graph. The application provides an intuitive interface to explore connections and relationships between cultural heritage locations and artifacts.

## Features

- **Interactive Knowledge Graph Visualization**: Force-directed graph using D3.js
- **Heritage Site Management**: Create and manage heritage sites with geographic coordinates
- **Heritage Object Tracking**: Catalog artifacts and objects with metadata
- **Relationship Mapping**: Define connections between sites and objects
- **Advanced Filtering**: Filter by category, country, and search terms
- **RESTful API**: Complete REST API for all data operations
- **Responsive Design**: Works on desktop and tablet devices
- **Admin Interface**: Django admin for content management

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: PostgreSQL
- **API**: Django REST Framework
- **Frontend**: HTML5, CSS3, JavaScript with D3.js
- **Media Handling**: Pillow for image processing
- **Utilities**: python-decouple for environment configuration

## Project Structure

```
heritage_kg/
├── heritage_kg/           # Main Django project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI application
│   └── asgi.py            # ASGI application
├── sites/                 # Django app for heritage sites
│   ├── models.py          # Database models
│   ├── admin.py           # Admin interface
│   └── migrations/        # Database migrations
├── api/                   # REST API endpoints
│   ├── views.py           # API views
│   ├── serializers.py     # Data serializers
│   ├── urls.py            # API routing
│   └── migrations/        # Database migrations
├── templates/             # HTML templates
│   └── index.html         # Main graph interface
├── static/                # Static files
│   ├── css/style.css      # Styling
│   └── js/graph.js        # D3.js graph logic
├── media/                 # User-uploaded media
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## Installation

### Prerequisites

- Python 3.9 or higher
- PostgreSQL 12 or higher
- pip and virtualenv

### Setup Steps

1. **Clone and navigate to the project directory**:
   ```bash
   cd HeritageKG
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a PostgreSQL database**:
   ```bash
   createdb heritage_kg
   ```

6. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your database credentials:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=heritage_kg
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

7. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

8. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

9. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

10. **Navigate to the application**:
    - Application: http://localhost:8000
    - Admin Interface: http://localhost:8000/admin

## Usage

### Adding Data

1. Go to the admin interface: http://localhost:8000/admin
2. Login with your superuser credentials
3. Add Countries, Categories, Heritage Sites, Objects, and Relationships

### Exploring the Graph

- **Pan and Zoom**: Use mouse to pan and scroll wheel to zoom
- **Click Nodes**: Select a node to view detailed information
- **Hover Nodes**: See node names on hover
- **Filter**: Use the sidebar filters to narrow down data
- **Search**: Search for specific sites or objects
- **Export**: Export the visualization as SVG

## API Endpoints

### Categories
- `GET /api/categories/` - List all categories
- `POST /api/categories/` - Create a category
- `GET /api/categories/{id}/` - Retrieve a category
- `PUT /api/categories/{id}/` - Update a category
- `DELETE /api/categories/{id}/` - Delete a category

### Countries
- `GET /api/countries/` - List all countries
- `POST /api/countries/` - Create a country
- `GET /api/countries/{id}/` - Retrieve a country

### Heritage Sites
- `GET /api/sites/` - List all sites
- `POST /api/sites/` - Create a site
- `GET /api/sites/{slug}/` - Retrieve a site
- `GET /api/sites/by_country/?country_id={id}` - Filter by country
- `GET /api/sites/by_category/?category_id={id}` - Filter by category
- `GET /api/sites/{slug}/objects/` - Get objects in a site
- `GET /api/sites/{slug}/relationships/` - Get relationships for a site

### Heritage Objects
- `GET /api/objects/` - List all objects
- `POST /api/objects/` - Create an object
- `GET /api/objects/{slug}/` - Retrieve an object
- `GET /api/objects/by_site/?site_id={id}` - Filter by site
- `GET /api/objects/by_category/?category_id={id}` - Filter by category

### Relationships
- `GET /api/relationships/` - List all relationships
- `POST /api/relationships/` - Create a relationship
- `GET /api/relationships/by_type/?type={type}` - Filter by type
- `GET /api/relationships/by_site/?site_id={id}` - Get site relationships

### Graph Data
- `GET /api/graph/list/` - Get complete graph data
- `GET /api/graph/filtered/?category={id}&country={id}` - Get filtered graph

## Database Models

### Category
- `name`: Category name
- `description`: Category description
- `color`: Hex color code for visualization

### Country
- `name`: Country name
- `code`: ISO country code
- `latitude`, `longitude`: Geographic center

### HeritageSite
- `name`: Site name
- `description`: Detailed description
- `location`: Address/location
- `country`: Foreign key to Country
- `latitude`, `longitude`: Precise coordinates
- `category`: Foreign key to Category
- `established_year`: Year established
- `status`: Site status (active, endangered, restored, planned)
- `image`: Site image

### HeritageObject
- `name`: Object name
- `description`: Detailed description
- `object_type`: Type of object (artifact, statue, manuscript, etc.)
- `site`: Foreign key to HeritageSite
- `category`: Foreign key to Category
- `material`: Material composition
- `creation_year`: Year created
- `dimensions`: Physical dimensions
- `condition`: Condition status (excellent, good, fair, poor)
- `image`: Object image

### Relationship
- `source`: Foreign key to HeritageSite
- `target`: Foreign key to HeritageObject
- `relationship_type`: Type of relationship
- `description`: Relationship description
- `strength`: Connection strength (0-1)

## Configuration

### Environment Variables
Copy `.env.example` to `.env` and configure:

```env
SECRET_KEY=your-secret-key-change-in-production
DEBUG=True/False
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=heritage_kg
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
After model changes:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating a Dump of Data
```bash
python manage.py dumpdata > data.json
```

### Loading Data
```bash
python manage.py loaddata data.json
```

## Production Deployment

### Security Considerations
1. Set `DEBUG=False` in production
2. Generate a secure `SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Use environment variables for all secrets
5. Enable HTTPS/SSL
6. Configure database backups

### Deployment Steps
1. Update environment variables
2. Run migrations
3. Collect static files: `python manage.py collectstatic`
4. Use a production WSGI server (Gunicorn, uWSGI)
5. Set up a reverse proxy (Nginx, Apache)
6. Configure database backups

## Troubleshooting

### Database Connection Error
- Verify PostgreSQL is running
- Check database credentials in `.env`
- Ensure database exists: `createdb heritage_kg`

### Migration Error
- Delete all migration files except `__init__.py` from `migrations/` folders
- Run: `python manage.py migrate --fake-initial`

### Static Files Not Loading
- Run: `python manage.py collectstatic --noinput`
- Check `STATIC_ROOT` and `STATIC_URL` settings

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions, please open an issue on the project repository.

## Acknowledgments

- Django community for the excellent framework
- D3.js for visualization capabilities
- PostgreSQL for robust data storage
