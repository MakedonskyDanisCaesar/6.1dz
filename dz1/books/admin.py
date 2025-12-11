from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id','title','author','published','created_at')
    list_filter = ('author','published')
    search_fields = ('title','author')
