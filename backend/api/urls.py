from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientViewSet, GenomicDataViewSet, AI_PredictionViewSet

router = DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'genomics', GenomicDataViewSet)
router.register(r'predictions', AI_PredictionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    
]