from django.contrib import admin
from .models import Movie,  Review

class MovieAdmin(admin.ModelAdmin):
    ordering = ['name']          # Sorts movies by name in the admin list view
    search_fields = ['name']     # Adds a search bar for movie name

admin.site.register(Movie, MovieAdmin)
admin.site.register(Review)

