from rest_framework import serializers
from .models import Patient, GenomicData, AI_Prediction

class GenomicDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenomicData
        fields = '__all__'

class AI_PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AI_Prediction
        fields = '__all__'

class PatientSerializer(serializers.ModelSerializer):
    # This allows us to see predictions and genomics directly within the patient data
    genomics = GenomicDataSerializer(many=True, read_only=True)
    predictions = AI_PredictionSerializer(many=True, read_only=True)

    class Meta:
        model = Patient
        fields = ['id', 'patient_id_hospital', 'age', 'gender', 'diagnosis', 'created_at', 'genomics', 'predictions']