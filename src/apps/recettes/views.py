from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializers import RecipeSerializer
from .serializers import RecipeWriteSerializer
from apps.recettes.models import Recipe
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
# from rest_framework.pagination import PageNumberPagination

# Create your views here.

class RecipeViewSet(ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['preparation_time','difficulty', 'category_id']
    search_fields = ['title']
    # pagination_class = PageNumberPagination

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return RecipeWriteSerializer
        return RecipeSerializer
