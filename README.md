# Healthcare Backend System

A Django REST Framework backend system for managing healthcare data including patients, doctors, and their relationships.

## Features

- **JWT Authentication**: Secure user registration and login
- **Patient Management**: CRUD operations for patient records
- **Doctor Management**: CRUD operations for doctor records
- **Patient-Doctor Mapping**: Assign doctors to patients
- **PostgreSQL Database**: Robust data storage
- **RESTful API**: Clean and consistent API endpoints

## Tech Stack

- Django 4.2.7
- Django REST Framework 3.14.0
- PostgreSQL
- JWT Authentication (djangorestframework-simplejwt)
- Python 3.8+

## Installation

### Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- pip (Python package installer)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd healthcare-backend
   ```

2. **Run the setup script**
   ```bash
   python setup.py
   ```

3. **Manual setup (alternative)**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Create .env file from template
   cp env_example.txt .env
   
   # Update .env with your database credentials
   
   # Run migrations
   python manage.py makemigrations
   python manage.py migrate
   
   # Create superuser
   python manage.py createsuperuser
   ```

4. **Run the server**
   ```bash
   python manage.py runserver
   ```

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=healthcare_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register a new user
- `POST /api/auth/login/` - Login user and get JWT tokens

### Patient Management
- `POST /api/patients/` - Create a new patient (Authenticated)
- `GET /api/patients/` - List all patients (Authenticated)
- `GET /api/patients/<id>/` - Get patient details (Authenticated)
- `PUT /api/patients/<id>/` - Update patient (Authenticated)
- `DELETE /api/patients/<id>/` - Delete patient (Authenticated)

### Doctor Management
- `POST /api/doctors/` - Create a new doctor (Authenticated)
- `GET /api/doctors/` - List all doctors (Authenticated)
- `GET /api/doctors/<id>/` - Get doctor details (Authenticated)
- `PUT /api/doctors/<id>/` - Update doctor (Authenticated)
- `DELETE /api/doctors/<id>/` - Delete doctor (Authenticated)

### Patient-Doctor Mapping
- `POST /api/mappings/` - Assign doctor to patient (Authenticated)
- `GET /api/mappings/` - List all mappings (Authenticated)
- `GET /api/mappings/<patient_id>/` - Get doctors for a patient (Authenticated)
- `DELETE /api/mappings/<id>/` - Remove doctor from patient (Authenticated)

## API Usage Examples

### Register a User
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
  }'
```

### Login
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepassword123"
  }'
```

### Create a Patient (with JWT token)
```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "name": "Jane Smith",
    "age": 30,
    "gender": "F",
    "phone": "1234567890",
    "email": "jane@example.com",
    "address": "123 Main St, City, State",
    "medical_history": "No significant medical history"
  }'
```

### Create a Doctor (with JWT token)
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "name": "Dr. Smith",
    "specialization": "CARDIOLOGY",
    "phone": "0987654321",
    "email": "dr.smith@hospital.com",
    "address": "456 Medical Center, City, State",
    "experience_years": 10,
    "qualification": "MD, Cardiology"
  }'
```

### Assign Doctor to Patient
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "patient": 1,
    "doctor": 1,
    "notes": "Regular checkup appointment"
  }'
```

## Database Models

### User
- Custom user model with email as username
- Fields: name, email, password

### Patient
- Fields: name, age, gender, phone, email, address, medical_history
- Created by authenticated user

### Doctor
- Fields: name, specialization, phone, email, address, experience_years, qualification
- Created by authenticated user

### PatientDoctorMapping
- Links patients to doctors
- Fields: patient, doctor, assigned_by, assigned_at, notes

## Security Features

- JWT token-based authentication
- User-specific data isolation
- Input validation and sanitization
- CORS configuration for frontend integration
- Environment variable configuration for sensitive data

## Testing

You can test the API endpoints using:
- Postman
- curl commands
- Django REST Framework browsable API
- Any HTTP client

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to manage data through the web interface.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
