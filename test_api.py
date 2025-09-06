#!/usr/bin/env python
"""
Simple API test script for Healthcare Backend
"""
import requests
import json


class HealthcareAPITester:
    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url
        self.token = None
        self.user_data = None
    
    def test_register(self):
        """Test user registration"""
        print("Testing user registration...")
        url = f"{self.base_url}/api/auth/register/"
        data = {
            "name": "Test User",
            "email": "test@example.com",
            "password": "testpassword123",
            "password_confirm": "testpassword123"
        }
        
        try:
            response = requests.post(url, json=data)
            if response.status_code == 201:
                self.user_data = response.json()
                self.token = self.user_data['tokens']['access']
                print("✅ Registration successful")
                return True
            else:
                print(f"❌ Registration failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"❌ Registration error: {e}")
            return False
    
    def test_login(self):
        """Test user login"""
        print("Testing user login...")
        url = f"{self.base_url}/api/auth/login/"
        data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        try:
            response = requests.post(url, json=data)
            if response.status_code == 200:
                self.user_data = response.json()
                self.token = self.user_data['tokens']['access']
                print("✅ Login successful")
                return True
            else:
                print(f"❌ Login failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def test_create_patient(self):
        """Test patient creation"""
        print("Testing patient creation...")
        url = f"{self.base_url}/api/patients/"
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {
            "name": "John Patient",
            "age": 35,
            "gender": "M",
            "phone": "1234567890",
            "email": "john@example.com",
            "address": "123 Main St, City, State",
            "medical_history": "No significant history"
        }
        
        try:
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 201:
                print("✅ Patient creation successful")
                return response.json()['id']
            else:
                print(f"❌ Patient creation failed: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"❌ Patient creation error: {e}")
            return None
    
    def test_create_doctor(self):
        """Test doctor creation"""
        print("Testing doctor creation...")
        url = f"{self.base_url}/api/doctors/"
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {
            "name": "Dr. Smith",
            "specialization": "CARDIOLOGY",
            "phone": "0987654321",
            "email": "dr.smith@hospital.com",
            "address": "456 Medical Center, City, State",
            "experience_years": 10,
            "qualification": "MD, Cardiology"
        }
        
        try:
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 201:
                print("✅ Doctor creation successful")
                return response.json()['id']
            else:
                print(f"❌ Doctor creation failed: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"❌ Doctor creation error: {e}")
            return None
    
    def test_create_mapping(self, patient_id, doctor_id):
        """Test patient-doctor mapping"""
        print("Testing patient-doctor mapping...")
        url = f"{self.base_url}/api/mappings/"
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {
            "patient": patient_id,
            "doctor": doctor_id,
            "notes": "Regular checkup appointment"
        }
        
        try:
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 201:
                print("✅ Mapping creation successful")
                return True
            else:
                print(f"❌ Mapping creation failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"❌ Mapping creation error: {e}")
            return False
    
    def test_get_patients(self):
        """Test getting patients list"""
        print("Testing patients list...")
        url = f"{self.base_url}/api/patients/"
        headers = {"Authorization": f"Bearer {self.token}"}
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                print("✅ Patients list retrieved successfully")
                return True
            else:
                print(f"❌ Patients list failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"❌ Patients list error: {e}")
            return False
    
    def run_all_tests(self):
        """Run all API tests"""
        print("🏥 Healthcare API Test Suite")
        print("=" * 50)
        
        # Test registration
        if not self.test_register():
            print("Registration failed, trying login...")
            if not self.test_login():
                print("Both registration and login failed. Exiting.")
                return
        
        # Test patient creation
        patient_id = self.test_create_patient()
        if not patient_id:
            print("Patient creation failed. Exiting.")
            return
        
        # Test doctor creation
        doctor_id = self.test_create_doctor()
        if not doctor_id:
            print("Doctor creation failed. Exiting.")
            return
        
        # Test mapping
        self.test_create_mapping(patient_id, doctor_id)
        
        # Test getting patients
        self.test_get_patients()
        
        print("\n" + "=" * 50)
        print("🎉 API tests completed!")


if __name__ == "__main__":
    tester = HealthcareAPITester()
    tester.run_all_tests()
