"""
Serializers for the API.
"""
from rest_framework import serializers
from sites.models import Category, Country, HeritageSite, HeritageObject, Relationship


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'color']


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'name', 'code', 'latitude', 'longitude']


class HeritageSiteListSerializer(serializers.ModelSerializer):
    country_name = serializers.CharField(source='country.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = HeritageSite
        fields = [
            'id', 'name', 'slug', 'description', 'location',
            'country', 'country_name', 'latitude', 'longitude',
            'category', 'category_name', 'image', 'established_year',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']


class HeritageSiteDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = HeritageSite
        fields = [
            'id', 'name', 'slug', 'description', 'location',
            'country', 'latitude', 'longitude',
            'category', 'image', 'established_year',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']


class HeritageSiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeritageSite
        fields = [
            'id', 'name', 'slug', 'description', 'location',
            'country', 'latitude', 'longitude',
            'category', 'image', 'established_year',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']


class HeritageObjectSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    site_name = serializers.CharField(source='site.name', read_only=True)

    class Meta:
        model = HeritageObject
        fields = [
            'id', 'name', 'slug', 'description', 'object_type',
            'category', 'category_name', 'site', 'site_name', 'image',
            'material', 'creation_year', 'dimensions', 'condition',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']


class RelationshipSerializer(serializers.ModelSerializer):
    source_name = serializers.CharField(source='source.name', read_only=True)
    target_name = serializers.CharField(source='target.name', read_only=True)

    class Meta:
        model = Relationship
        fields = [
            'id', 'source', 'source_name',
            'target', 'target_name',
            'relationship_type', 'description', 'strength',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class GraphDataSerializer(serializers.Serializer):
    """Serializer for knowledge graph visualization data."""
    nodes = serializers.SerializerMethodField()
    edges = serializers.SerializerMethodField()

    def get_nodes(self, obj):
        sites = HeritageSite.objects.all()
        objects = HeritageObject.objects.all()

        nodes = []
        
        # Add sites as nodes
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

        # Add objects as nodes
        for obj in objects:
            nodes.append({
                'id': f'object_{obj.id}',
                'name': obj.name,
                'type': 'object',
                'category': obj.category.name if obj.category else 'Unknown',
                'color': obj.category.color if obj.category else '#999999',
                'size': 4,
            })

        return nodes

    def get_edges(self, obj):
        relationships = Relationship.objects.all()
        edges = []

        for rel in relationships:
            edges.append({
                'source': f'site_{rel.source.id}',
                'target': f'object_{rel.target.id}',
                'type': rel.relationship_type,
                'strength': rel.strength,
                'label': rel.relationship_type.replace('_', ' ').title(),
            })

        return edges
