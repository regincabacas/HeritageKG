"""
Admin configuration for the sites app.
"""
from django.contrib import admin
from .models import Category, Country, HeritageSite, HeritageObject, Relationship


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'color')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'latitude', 'longitude')
    search_fields = ('name', 'code')
    ordering = ('name',)


@admin.register(HeritageSite)
class HeritageSiteAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'category', 'status', 'established_year')
    list_filter = ('country', 'category', 'status', 'created_at')
    search_fields = ('name', 'location', 'description')
    readonly_fields = ('slug', 'created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'category')
        }),
        ('Location', {
            'fields': ('location', 'country', 'latitude', 'longitude')
        }),
        ('Details', {
            'fields': ('image', 'established_year', 'status')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(HeritageObject)
class HeritageObjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'object_type', 'site', 'category', 'condition')
    list_filter = ('category', 'condition', 'site', 'created_at')
    search_fields = ('name', 'description', 'object_type', 'material')
    readonly_fields = ('slug', 'created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'object_type', 'category')
        }),
        ('Location', {
            'fields': ('site',)
        }),
        ('Physical Attributes', {
            'fields': ('image', 'material', 'creation_year', 'dimensions', 'condition')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Relationship)
class RelationshipAdmin(admin.ModelAdmin):
    list_display = ('source', 'relationship_type', 'target', 'strength')
    list_filter = ('relationship_type', 'source', 'created_at')
    search_fields = ('source__name', 'target__name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Relationship', {
            'fields': ('source', 'target', 'relationship_type')
        }),
        ('Details', {
            'fields': ('description', 'strength')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
