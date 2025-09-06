# Healthcare Backend - Project Structure

```
healthcare_backend/
├── healthcare_backend/          # Main Django project directory
│   ├── __init__.py
│   ├── settings.py             # Django settings with PostgreSQL, JWT, CORS config
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
│
├── authentication/             # Authentication app
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py               # Custom User model
│   ├── serializers.py          # Registration, login, user serializers
│   ├── views.py                # Register and login views
│   ├── urls.py                 # Auth URL patterns
│   └── admin.py                # User admin configuration
│
├── patients/                   # Patient management app
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py               # Patient model
│   ├── serializers.py          # Patient serializer with validation
│   ├── views.py                # Patient CRUD views
│   ├── urls.py                 # Patient URL patterns
│   └── admin.py                # Patient admin configuration
│
├── doctors/                    # Doctor management app
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py               # Doctor model with specializations
│   ├── serializers.py          # Doctor serializer with validation
│   ├── views.py                # Doctor CRUD views
│   ├── urls.py                 # Doctor URL patterns
│   └── admin.py                # Doctor admin configuration
│
├── mappings/                   # Patient-Doctor mapping app
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py               # PatientDoctorMapping model
│   ├── serializers.py          # Mapping serializers
│   ├── views.py                # Mapping CRUD views
│   ├── urls.py                 # Mapping URL patterns
│   └── admin.py                # Mapping admin configuration
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── env_example.txt             # Environment variables template
├── setup.py                    # Automated setup script
├── run_migrations.py           # Migration runner script
├── test_api.py                 # API testing script
├── README.md                   # Comprehensive documentation
└── PROJECT_STRUCTURE.md        # This file
```

## Key Features Implemented

### 🔐 Authentication System
- Custom User model with email as username
- JWT token-based authentication
- Secure registration and login endpoints
- Password validation

### 👥 Patient Management
- Complete CRUD operations
- User-specific patient isolation
- Comprehensive patient data fields
- Input validation and sanitization

### 👨‍⚕️ Doctor Management
- Complete CRUD operations
- Specialization categorization
- Experience and qualification tracking
- User-specific doctor isolation

### 🔗 Patient-Doctor Mapping
- Assign doctors to patients
- Prevent duplicate assignments
- Track assignment history
- User-specific mapping isolation

### 🛡️ Security Features
- JWT authentication on all protected endpoints
- User data isolation (users can only access their own data)
- Input validation and sanitization
- CORS configuration for frontend integration
- Environment variable configuration

### 📊 Database Design
- PostgreSQL database with proper relationships
- Foreign key constraints
- Unique constraints to prevent duplicates
- Proper indexing and ordering

### 🧪 Testing & Documentation
- Comprehensive API testing script
- Detailed README with examples
- Postman-ready API documentation
- Setup and migration scripts

## API Endpoints Summary

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| POST | `/api/auth/register/` | Register new user | No |
| POST | `/api/auth/login/` | Login user | No |
| POST | `/api/patients/` | Create patient | Yes |
| GET | `/api/patients/` | List patients | Yes |
| GET | `/api/patients/<id>/` | Get patient details | Yes |
| PUT | `/api/patients/<id>/` | Update patient | Yes |
| DELETE | `/api/patients/<id>/` | Delete patient | Yes |
| POST | `/api/doctors/` | Create doctor | Yes |
| GET | `/api/doctors/` | List doctors | Yes |
| GET | `/api/doctors/<id>/` | Get doctor details | Yes |
| PUT | `/api/doctors/<id>/` | Update doctor | Yes |
| DELETE | `/api/doctors/<id>/` | Delete doctor | Yes |
| POST | `/api/mappings/` | Assign doctor to patient | Yes |
| GET | `/api/mappings/` | List all mappings | Yes |
| GET | `/api/mappings/<patient_id>/` | Get patient's doctors | Yes |
| DELETE | `/api/mappings/<id>/` | Remove doctor from patient | Yes |

## Quick Start Commands

1. **Setup**: `python setup.py`
2. **Migrations**: `python run_migrations.py`
3. **Create Superuser**: `python manage.py createsuperuser`
4. **Run Server**: `python manage.py runserver`
5. **Test API**: `python test_api.py`

## Environment Variables Required

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=healthcare_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```
