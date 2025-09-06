from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """List all doctors or create a new doctor"""
    serializer_class = DoctorSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Doctor.objects.filter(created_by=self.request.user)
        return Doctor.objects.all()
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(created_by=self.request.user)
        else:
            # For testing purposes, create without user
            serializer.save()


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a doctor"""
    serializer_class = DoctorSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Doctor.objects.filter(created_by=self.request.user)
        return Doctor.objects.all()
