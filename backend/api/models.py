from django.db import models
import uuid


class Patient(models.Model):
    # Use UUID for anonymization (crucial in healthcare / GDPR compliance)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient_id_hospital = models.CharField(
        max_length=100,
        unique=True,
        help_text="Anonymized hospital patient ID"
    )
    age = models.IntegerField()
    gender = models.CharField(
        max_length=10,
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')]
    )
    diagnosis = models.CharField(
        max_length=255,
        help_text="Type of diagnosed cancer"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Patient {self.patient_id_hospital} - {self.diagnosis}"


class GenomicData(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='genomics'
    )
    # Store raw genomic file or gene expression results
    expression_data_file = models.FileField(
        upload_to='genomics_data/'
    )
    sequencing_method = models.CharField(
        max_length=100,
        default="RNA-Seq"
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Genomics for {self.patient.patient_id_hospital}"


class AI_Prediction(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='predictions'
    )
    model_version = models.CharField(
        max_length=50,
        help_text="Version of the AI model used"
    )
    prediction_result = models.JSONField(
        help_text="Prediction output (e.g., probabilities)"
    )
    confidence_score = models.FloatField(
        help_text="Model confidence score (0 to 1)"
    )
    is_quantum_powered = models.BooleanField(
        default=False,
        help_text="Indicates whether quantum computation was used"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction for {self.patient.patient_id_hospital} - {self.confidence_score * 100}%"