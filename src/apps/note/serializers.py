from rest_framework import serializers

from apps.note.models import Note
from apps.recettes.models import Recipe


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["valeur","commentaire","date_notation"]
    

class NoteWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["valeur","commentaire","date_notation","recipe"]

        recipe = serializers.PrimaryKeyRelatedField(
            queryset=Recipe.objects.all(),
            required=True
        )