from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import get_object_or_404

from .models import ConstructionCompany, Building, Comment
from .serializers import (
    ConstructionCompanySerializer,
    ConstructionCompanyDetailSerializer,
    BuildingSerializer,
    CommentSerializer
)


class ConstructionCompanyViewSet(ModelViewSet):
    queryset = ConstructionCompany.objects.all()\
        .defer('description', 'created_at')\
        .prefetch_related('buildings')

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return ConstructionCompanyDetailSerializer
        return ConstructionCompanySerializer


class BuildingViewSet(ModelViewSet):
    queryset = Building.objects.all()\
        .only('id', 'name', 'address', 'company_id')\
        .select_related('company')

    serializer_class = BuildingSerializer


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()\
        .select_related('building', 'user')

    serializer_class = CommentSerializer

    def perform_create(self, serializer):
        building = get_object_or_404(Building, id=self.kwargs.get('building_id'))
        serializer.validated_data['building'] = building
        serializer.validated_data['user'] = self.request.user
        serializer.save()