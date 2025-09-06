from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """Serializer for PatientDoctorMapping model"""
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)
    assigned_by_name = serializers.CharField(source='assigned_by.name', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_details', 'doctor_details',
            'assigned_by', 'assigned_by_name', 'assigned_at', 'notes'
        ]
        read_only_fields = ['id', 'assigned_by', 'assigned_at']
    
    def validate(self, attrs):
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        
        # Check if patient and doctor belong to the same user
        if patient.created_by != doctor.created_by:
            raise serializers.ValidationError("Patient and doctor must be created by the same user")
        
        # Check if mapping already exists
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError("This patient is already assigned to this doctor")
        
        return attrs


class PatientDoctorMappingCreateSerializer(serializers.ModelSerializer):
    """Simplified serializer for creating mappings"""
    
    class Meta:
        model = PatientDoctorMapping
        fields = ['patient', 'doctor', 'notes']
    
    def validate(self, attrs):
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        
        # Check if patient and doctor belong to the same user
        if patient.created_by != doctor.created_by:
            raise serializers.ValidationError("Patient and doctor must be created by the same user")
        
        # Check if mapping already exists
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError("This patient is already assigned to this doctor")
        
        return attrs
