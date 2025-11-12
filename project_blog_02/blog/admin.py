from django.contrib import admin
from .models import Post, Category, Location


# Русификация админки
admin.site.site_title = 'Администрирование — Блог'
admin.site.site_header = 'Админ-панель — Блог'
admin.site.index_title = 'Администрирование'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'location', 'pub_date', 'is_published')
    list_filter = ('is_published', 'pub_date', 'category')
    list_editable = ('is_published',)
    search_fields = ('title', 'text')
    readonly_fields = ('created_at',)
