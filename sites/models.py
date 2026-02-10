"""
Models for the sites app representing heritage sites and objects.
"""
from django.db import models
from django.core.validators import URLValidator
from django.utils.text import slugify


class Category(models.Model):
    """Category for classifying heritage objects and sites."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, default='#000000', help_text='Hex color code')

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Country(models.Model):
    """Country model for geographic classification."""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=2, unique=True, help_text='ISO 3166-1 alpha-2 code')
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Countries'
        ordering = ['name']

    def __str__(self):
        return self.name


class HeritageSite(models.Model):
    """Model representing a heritage site."""
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    location = models.CharField(max_length=255)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='sites')
    latitude = models.FloatField()
    longitude = models.FloatField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='sites')
    
    image = models.ImageField(upload_to='sites/', blank=True, null=True)
    established_year = models.IntegerField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('active', 'Active'),
            ('endangered', 'Endangered'),
            ('restored', 'Restored'),
            ('planned', 'Planned'),
        ],
        default='active'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['country', 'category']),
            models.Index(fields=['status']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class HeritageObject(models.Model):
    """Model representing a heritage object or artifact."""
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    object_type = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='objects')
    
    site = models.ForeignKey(
        HeritageSite,
        on_delete=models.CASCADE,
        related_name='objects',
        null=True,
        blank=True
    )
    
    image = models.ImageField(upload_to='objects/', blank=True, null=True)
    material = models.CharField(max_length=100, blank=True)
    creation_year = models.IntegerField(null=True, blank=True)
    dimensions = models.CharField(max_length=100, blank=True, help_text='e.g., 10cm x 20cm x 30cm')
    condition = models.CharField(
        max_length=20,
        choices=[
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        default='good'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['site', 'category']),
            models.Index(fields=['condition']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Relationship(models.Model):
    """Model representing relationships between heritage sites and objects."""
    RELATIONSHIP_TYPES = [
        ('contained_in', 'Contained In'),
        ('part_of', 'Part Of'),
        ('related_to', 'Related To'),
        ('originated_from', 'Originated From'),
        ('influences', 'Influences'),
        ('inspired_by', 'Inspired By'),
        ('contemporary_with', 'Contemporary With'),
    ]

    source = models.ForeignKey(
        HeritageSite,
        on_delete=models.CASCADE,
        related_name='relationships_from'
    )
    target = models.ForeignKey(
        HeritageObject,
        on_delete=models.CASCADE,
        related_name='relationships_to'
    )
    relationship_type = models.CharField(max_length=20, choices=RELATIONSHIP_TYPES)
    description = models.TextField(blank=True)
    strength = models.FloatField(
        default=1.0,
        help_text='Connection strength from 0 to 1'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('source', 'target', 'relationship_type')
        ordering = ['-strength', 'relationship_type']
        indexes = [
            models.Index(fields=['source', 'target']),
            models.Index(fields=['relationship_type']),
        ]

    def __str__(self):
        return f"{self.source.name} - {self.relationship_type} - {self.target.name}"
