from django.contrib import admin

from .models import Artist, NeedleType, Style, StylePhoto


class StylePhotoInline(admin.TabularInline):
    model = StylePhoto
    extra = 1
    autocomplete_fields = ["artist"]


@admin.register(Style)
class StyleAdmin(admin.ModelAdmin):
    inlines = [StylePhotoInline]


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    search_fields = ["name"]
    autocomplete_fields = ["products"]
    filter_horizontal = ["styles"]


admin.site.register(NeedleType)
