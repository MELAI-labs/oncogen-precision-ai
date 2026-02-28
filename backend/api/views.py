from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Patient, GenomicData, AI_Prediction
from .serializers import PatientSerializer, GenomicDataSerializer, AI_PredictionSerializer

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class GenomicDataViewSet(viewsets.ModelViewSet):
    queryset = GenomicData.objects.all()
    serializer_class = GenomicDataSerializer

class AI_PredictionViewSet(viewsets.ModelViewSet):
    queryset = AI_Prediction.objects.all()
    serializer_class = AI_PredictionSerializer
