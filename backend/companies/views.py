from rest_framework import viewsets
from .models import Company
from .serializers import CompanySerializer
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt


@method_decorator(csrf_exempt, name='dispatch')
class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all().order_by('-created_time')
    serializer_class = CompanySerializer