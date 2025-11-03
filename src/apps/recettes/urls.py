from django.urls import path, include

from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from apps.note.views import NoteViewSet






router = routers.DefaultRouter()

router.register(r'recipes', views.RecipeViewSet, basename='recette')

recipe_router = routers.NestedDefaultRouter(router, "recipes", lookup="recipe")
recipe_router.register("notes", NoteViewSet, basename = "recipe-note")

urlpatterns = [
    path('', include(router.urls)),
    path('', include(recipe_router.urls)),
]
