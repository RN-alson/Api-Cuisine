from django.shortcuts import render

# Create your views here.

from rest_framework.viewsets import ModelViewSet
from apps.note.models import Note
from apps.note.serializers import NoteSerializer
from apps.note.serializers import NoteWriteSerializer


class NoteViewSet(ModelViewSet):
    queryset= Note.objects.all()
    serializer_class = NoteSerializer

    def get_serializer_class(self):
        if self.action in ['create','update','partial_update']:
            return NoteWriteSerializer
        return NoteSerializer

    

