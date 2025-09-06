from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingCreateSerializer
from patients.models import Patient


class PatientDoctorMappingListCreateView(generics.ListCreateAPIView):
    """List all patient-doctor mappings or create a new mapping"""
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PatientDoctorMappingCreateSerializer
        return PatientDoctorMappingSerializer
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return PatientDoctorMapping.objects.filter(assigned_by=self.request.user)
        return PatientDoctorMapping.objects.all()
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(assigned_by=self.request.user)
        else:
            # For testing purposes, create without user
            serializer.save()


class PatientDoctorMappingDetailView(generics.RetrieveDestroyAPIView):
    """Retrieve or delete a patient-doctor mapping"""
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return PatientDoctorMapping.objects.filter(assigned_by=self.request.user)
        return PatientDoctorMapping.objects.all()


@api_view(['GET'])
def get_patient_doctors(request, patient_id):
    """Get all doctors assigned to a specific patient"""
    try:
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(patient=patient, assigned_by=request.user)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Patient.DoesNotExist:
        return Response({'error': 'Patient not found'}, status=status.HTTP_404_NOT_FOUND)
