from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import ConstructionCompanyViewSet, BuildingViewSet, CommentViewSet

router = SimpleRouter()
router.register('companies', ConstructionCompanyViewSet)
router.register('buildings', BuildingViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # Comment URL → building_id orqali
    path('buildings/<int:building_id>/comments/',
         CommentViewSet.as_view({'get': 'list', 'post': 'create'})),

    path('buildings/<int:building_id>/comments/<int:pk>/',
         CommentViewSet.as_view({'get': 'retrieve', 'put': 'update',
                                 'patch': 'partial_update', 'delete': 'destroy'})),
]