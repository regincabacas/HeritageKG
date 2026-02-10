"""
URL configuration for API endpoints.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet, CountryViewSet, HeritageSiteViewSet,
    HeritageObjectViewSet, RelationshipViewSet, GraphViewSet
)

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'countries', CountryViewSet, basename='country')
router.register(r'sites', HeritageSiteViewSet, basename='site')
router.register(r'objects', HeritageObjectViewSet, basename='object')
router.register(r'relationships', RelationshipViewSet, basename='relationship')
router.register(r'graph', GraphViewSet, basename='graph')

urlpatterns = [
    path('', include(router.urls)),
]
