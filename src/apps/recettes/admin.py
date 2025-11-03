from django.contrib import admin

# Register your models here.

from apps.recettes.models import Recipe

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "description",
        "preparation_time",
        "cooking_time",
        "difficulty",
        "instructions",
        "thumbnail",
        "created_at"
    )

    list_editable = (
        "preparation_time",
        "cooking_time",
        "difficulty",
        "thumbnail",
    )

    empty_display_value = "inconnu"
