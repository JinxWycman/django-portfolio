from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")   # columns in the list view
    search_fields = ("title", "description") # adds a search bar
    list_filter = ("created_at",)            # filters by date
    prepopulated_fields = {"slug": ("title",)}  # auto-fill slug from title
