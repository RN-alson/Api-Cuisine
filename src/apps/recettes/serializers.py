from rest_framework import serializers
from apps.recettes.models import Recipe
from apps.category.models import Category
from apps.note.models import Note
from apps.category.serializers import CategorySerializer
from apps.note.serializers import NoteSerializer



class RecipeSerializer(serializers.ModelSerializer):

    moyenne_note = serializers.SerializerMethodField()
    total_note = serializers.SerializerMethodField()

    class Meta:
        model = Recipe
        fields = ["id","title","description","preparation_time","category", "note" ,"moyenne_note","total_note", "cooking_time","difficulty","servings","instructions","thumbnail","created_at"]
    
    category = CategorySerializer()
    note = NoteSerializer(many=True, read_only=True)

    def get_moyenne_note(self, obj):
        notes = Note.objects.filter(recipe=obj)
        if notes.exists():
            return round(sum(n.valeur for n in notes) / notes.count(), 1)
        return 0
    def get_total_note(self, obj):
        return  Note.objects.filter(recipe=obj).count()


class RecipeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipe
        fields = ["id", "title", "description", "preparation_time", "category", 
                  "cooking_time", "difficulty", "servings", "instructions", 
                  "thumbnail", "created_at"]
    
    # Accepter l'ID directement pour category
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=True
    )

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["valeur","commentaire","date_notation"]
    
    def create(self, validated_data):
        recipe_id = self.context["recipe_id"]
        Note.objects.create(recipe_id = recipe_id, **validated_data)