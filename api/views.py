"""
Views for the REST API.
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Q

from sites.models import Category, Country, HeritageSite, HeritageObject, Relationship
from .serializers import (
    CategorySerializer, CountrySerializer, HeritageSiteSerializer,
    HeritageObjectSerializer, RelationshipSerializer, GraphDataSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet for Category model."""
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name']

    def get_queryset(self):
        return Category.objects.all()



class CountryViewSet(viewsets.ModelViewSet):
    """ViewSet for Country model."""
    serializer_class = CountrySerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'code']
    ordering_fields = ['name']

    def get_queryset(self):
        return Country.objects.all()


class HeritageSiteViewSet(viewsets.ModelViewSet):
    """ViewSet for HeritageSite model."""
    serializer_class = HeritageSiteSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'location', 'description']
    ordering_fields = ['name', 'established_year', 'created_at']
    lookup_field = 'slug'

    def get_queryset(self):
        return HeritageSite.objects.all()

    @action(detail=False, methods=['get'])
    def by_country(self, request):
        """Get sites filtered by country."""
        country_id = request.query_params.get('country_id')
        if country_id:
            sites = HeritageSite.objects.filter(country_id=country_id)
            serializer = self.get_serializer(sites, many=True)
            return Response(serializer.data)
        return Response({'error': 'country_id required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get sites filtered by category."""
        category_id = request.query_params.get('category_id')
        if category_id:
            sites = HeritageSite.objects.filter(category_id=category_id)
            serializer = self.get_serializer(sites, many=True)
            return Response(serializer.data)
        return Response({'error': 'category_id required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'])
    def objects(self, request, slug=None):
        """Get all objects associated with a site."""
        site = self.get_object()
        objects = site.objects.all()
        serializer = HeritageObjectSerializer(objects, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def relationships(self, request, slug=None):
        """Get all relationships for a site."""
        site = self.get_object()
        relationships = Relationship.objects.filter(source=site)
        serializer = RelationshipSerializer(relationships, many=True)
        return Response(serializer.data)


class HeritageObjectViewSet(viewsets.ModelViewSet):
    """ViewSet for HeritageObject model."""
    serializer_class = HeritageObjectSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'object_type', 'material']
    ordering_fields = ['name', 'creation_year', 'created_at']
    lookup_field = 'slug'

    def get_queryset(self):
        return HeritageObject.objects.all()

    @action(detail=False, methods=['get'])
    def by_site(self, request):
        """Get objects filtered by site."""
        site_id = request.query_params.get('site_id')
        if site_id:
            objects = HeritageObject.objects.filter(site_id=site_id)
            serializer = self.get_serializer(objects, many=True)
            return Response(serializer.data)
        return Response({'error': 'site_id required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get objects filtered by category."""
        category_id = request.query_params.get('category_id')
        if category_id:
            objects = HeritageObject.objects.filter(category_id=category_id)
            serializer = self.get_serializer(objects, many=True)
            return Response(serializer.data)
        return Response({'error': 'category_id required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'])
    def relationships(self, request, slug=None):
        """Get all relationships for an object."""
        obj = self.get_object()
        relationships = Relationship.objects.filter(target=obj)
        serializer = RelationshipSerializer(relationships, many=True)
        return Response(serializer.data)


class RelationshipViewSet(viewsets.ModelViewSet):
    """ViewSet for Relationship model."""
    serializer_class = RelationshipSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['strength', 'relationship_type', 'created_at']

    def get_queryset(self):
        return Relationship.objects.all()

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Get relationships filtered by type."""
        rel_type = request.query_params.get('type')
        if rel_type:
            relationships = Relationship.objects.filter(relationship_type=rel_type)
            serializer = self.get_serializer(relationships, many=True)
            return Response(serializer.data)
        return Response({'error': 'type parameter required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def by_site(self, request):
        """Get relationships for a specific site."""
        site_id = request.query_params.get('site_id')
        if site_id:
            relationships = Relationship.objects.filter(source_id=site_id)
            serializer = self.get_serializer(relationships, many=True)
            return Response(serializer.data)
        return Response({'error': 'site_id required'}, status=status.HTTP_400_BAD_REQUEST)


class GraphViewSet(viewsets.ViewSet):
    """ViewSet for knowledge graph visualization data."""
    permission_classes = [AllowAny]

    @action(detail=False, methods=['get'], name='get-graph-data')
    def data(self, request):
        """Get all nodes and edges for graph visualization."""
        serializer = GraphDataSerializer({})
        return Response(serializer.data)

    @action(detail=False, methods=['get'], name='get-filtered-graph')
    def filtered(self, request):
        """Get filtered graph data based on query parameters."""
        category_id = request.query_params.get('category')
        country_id = request.query_params.get('country')

        sites = HeritageSite.objects.all()
        objects = HeritageObject.objects.all()
        relationships = Relationship.objects.all()

        if category_id:
            sites = sites.filter(category_id=category_id)
            objects = objects.filter(category_id=category_id)

        if country_id:
            sites = sites.filter(country_id=country_id)

        nodes = []
        object_ids = set()

        # Add sites
        for site in sites:
            nodes.append({
                'id': f'site_{site.id}',
                'name': site.name,
                'type': 'site',
                'category': site.category.name if site.category else 'Unknown',
                'color': site.category.color if site.category else '#999999',
                'x': site.longitude,
                'y': site.latitude,
            })

        # Add objects and collect their IDs
        for obj in objects:
            object_ids.add(obj.id)
            nodes.append({
                'id': f'object_{obj.id}',
                'name': obj.name,
                'type': 'object',
                'category': obj.category.name if obj.category else 'Unknown',
                'color': obj.category.color if obj.category else '#999999',
                'size': 4,
            })

        # Add filtered relationships
        edges = []
        for rel in relationships:
            if rel.target.id in object_ids:
                edges.append({
                    'source': f'site_{rel.source.id}',
                    'target': f'object_{rel.target.id}',
                    'type': rel.relationship_type,
                    'strength': rel.strength,
                    'label': rel.relationship_type.replace('_', ' ').title(),
                })

        return Response({'nodes': nodes, 'edges': edges})
