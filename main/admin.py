from django.contrib import admin
from .models import Category, News, Appeal
from django.contrib import admin

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'pub_date']
    list_filter = ['category', 'pub_date']
    search_fields = ['title', 'content']
    date_hierarchy = 'pub_date'

@admin.register(Appeal)
class AppealAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['title', 'text', 'user__username']
    readonly_fields = ['created_at']

