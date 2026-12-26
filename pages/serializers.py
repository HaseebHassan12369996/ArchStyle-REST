from rest_framework import serializers
from .models import ArchitectureStyle

class ArchitectureStyleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchitectureStyle
        fields = ['id', 'name', 'category', 'description', 'example', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
