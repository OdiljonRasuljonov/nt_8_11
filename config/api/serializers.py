from rest_framework import serializers
from .models import ConstructionCompany, Building, Comment


class ConstructionCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionCompany
        fields = ['id', 'name', 'phone', 'logo']


class BuildingShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = ['id', 'name', 'description', 'address']


class ConstructionCompanyDetailSerializer(serializers.ModelSerializer):
    buildings = BuildingShortSerializer(many=True, read_only=True)

    class Meta:
        model = ConstructionCompany
        fields = ['id', 'name', 'description', 'phone', 'logo',
                  'created_at', 'buildings']


class BuildingSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source='company.name')

    class Meta:
        model = Building
        fields = ['id', 'name', 'address', 'company']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'message', 'created_at', 'building', 'user']
        read_only_fields = ['user', 'building']