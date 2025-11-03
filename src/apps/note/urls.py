from django.urls import path, include

from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers


router = routers.DefaultRouter()

router.register(r'note', views.NoteViewSet, basename='note')

urlpatterns = [
    path('', include(router.urls)),
]