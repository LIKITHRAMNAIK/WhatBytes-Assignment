# Healthcare Backend - Complete Testing Guide

## 🎯 Expected Outcomes Verification

### **1. Users should be able to register and log in**

#### Test Registration:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123"
  }'
```

**Expected Response:**
```json
{
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "date_joined": "2024-01-01T12:00:00Z"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  }
}
```

#### Test Login:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

**Expected Response:**
```json
{
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "date_joined": "2024-01-01T12:00:00Z"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  }
}
```

### **2. Authenticated users should be able to add and manage patient and doctor records**

#### Create Patient:
```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "name": "Jane Patient",
    "age": 30,
    "gender": "F",
    "phone": "1234567890",
    "email": "jane@example.com",
    "address": "123 Main St, City, State",
    "medical_history": "No significant medical history"
  }'
```

#### Create Doctor:
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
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

#### Get All Patients:
```bash
curl -X GET http://127.0.0.1:8000/api/patients/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get All Doctors:
```bash
curl -X GET http://127.0.0.1:8000/api/doctors/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Update Patient:
```bash
curl -X PUT http://127.0.0.1:8000/api/patients/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "name": "Jane Updated Patient",
    "age": 31,
    "gender": "F",
    "phone": "1234567890",
    "email": "jane.updated@example.com",
    "address": "123 Updated St, City, State",
    "medical_history": "Updated medical history"
  }'
```

#### Delete Patient:
```bash
curl -X DELETE http://127.0.0.1:8000/api/patients/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### **3. Patients should be able to be assigned to doctors**

#### Assign Doctor to Patient:
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "patient": 1,
    "doctor": 1,
    "notes": "Regular checkup appointment"
  }'
```

#### Get All Mappings:
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get Doctors for Specific Patient:
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Remove Doctor from Patient:
```bash
curl -X DELETE http://127.0.0.1:8000/api/mappings/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### **4. Data should be stored securely in PostgreSQL**

#### Switch to PostgreSQL:

1. **Install PostgreSQL** on your system
2. **Create Database:**
   ```sql
   CREATE DATABASE healthcare_db;
   CREATE USER healthcare_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;
   ```

3. **Update .env file:**
   ```env
   DATABASE_NAME=healthcare_db
   DATABASE_USER=healthcare_user
   DATABASE_PASSWORD=your_password
   DATABASE_HOST=localhost
   DATABASE_PORT=5432
   ```

4. **Update settings.py** to use PostgreSQL:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': config('DATABASE_NAME', default='healthcare_db'),
           'USER': config('DATABASE_USER', default='postgres'),
           'PASSWORD': config('DATABASE_PASSWORD', default='password'),
           'HOST': config('DATABASE_HOST', default='localhost'),
           'PORT': config('DATABASE_PORT', default='5432'),
       }
   }
   ```

5. **Run Migrations:**
   ```bash
   python manage.py migrate
   ```

## 🧪 Complete Test Workflow

### **Step 1: Start Server**
```bash
python manage.py runserver
```

### **Step 2: Register User**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com", "password": "testpass123", "password_confirm": "testpass123"}'
```

### **Step 3: Login and Get Token**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "testpass123"}'
```

### **Step 4: Create Patient**
```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"name": "John Patient", "age": 25, "gender": "M", "phone": "1234567890", "email": "john@example.com", "address": "123 Main St", "medical_history": "None"}'
```

### **Step 5: Create Doctor**
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"name": "Dr. Jane", "specialization": "CARDIOLOGY", "phone": "0987654321", "email": "dr.jane@hospital.com", "address": "456 Medical St", "experience_years": 5, "qualification": "MD"}'
```

### **Step 6: Assign Doctor to Patient**
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"patient": 1, "doctor": 1, "notes": "Regular checkup"}'
```

### **Step 7: Verify Assignment**
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/1/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 🔍 Verification Checklist

- [ ] User registration works
- [ ] User login returns JWT tokens
- [ ] Patient creation requires authentication
- [ ] Doctor creation requires authentication
- [ ] Patient listing shows only user's patients
- [ ] Doctor listing shows only user's doctors
- [ ] Patient-doctor assignment works
- [ ] Patient's doctors can be retrieved
- [ ] Assignment can be removed
- [ ] Data is stored in database
- [ ] All endpoints return proper HTTP status codes
- [ ] Error handling works for invalid data
- [ ] Authentication is required for protected endpoints

## 🚀 Quick Test Script

Run the provided `test_api.py` script:
```bash
python test_api.py
```

This will automatically test all the main functionality and provide a comprehensive report.
