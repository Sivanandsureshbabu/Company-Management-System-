from rest_framework import serializers
from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            'id',
            'company_name',
            'email',
            'company_code',
            'website',
            'created_time',
        ]
        read_only_fields = ['id', 'created_time']

    def validate_company_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Company name cannot be empty.")
        if len(value) < 5:
            raise serializers.ValidationError("Company name must be at least 5 characters.")
        return value
