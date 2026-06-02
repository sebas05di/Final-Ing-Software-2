from django.contrib import admin
from django.utils.html import format_html

from .models import Producto


@admin.register(Producto)
class PersonalAdmin(admin.ModelAdmin):
    list_display = (
        "imagen_previa",
        "codigo",
        "nombre",
        "categoria",
        "precio",
        "destacado",
        "fecha_creacion",
    )
    search_fields = ("nombre", "codigo")
    list_filter = ("categoria", "destacado")
    ordering = ("nombre",)
    list_per_page = 10
    date_hierarchy = "fecha_creacion"
    readonly_fields = ("fecha_creacion", "imagen_previa_grande")
    list_display_links = ("codigo", "nombre")
    empty_value_display = "Sin información"

    fieldsets = (
        (
            "Información general",
            {
                "fields": (
                    "codigo",
                    "nombre",
                    "categoria",
                    "precio",
                    "destacado",
                )
            },
        ),
        (
            "Contenido del producto",
            {
                "fields": (
                    "descripcion",
                    "imagen_url",
                    "imagen_previa_grande",
                    "enlace_oficial",
                )
            },
        ),
        (
            "Auditoría",
            {
                "fields": ("fecha_creacion",),
                "classes": ("collapse",),
            },
        ),
    )

    def imagen_previa(self, obj):
        if not obj.imagen_url:
            return "Sin imagen"
        return format_html(
            '<img src="{}" style="width:70px;height:54px;object-fit:cover;border-radius:6px;" />',
            obj.imagen_url,
        )

    imagen_previa.short_description = "Imagen"

    def imagen_previa_grande(self, obj):
        if not obj.imagen_url:
            return "Sin imagen"
        return format_html(
            '<img src="{}" style="max-width:360px;width:100%;border-radius:8px;" />',
            obj.imagen_url,
        )

    imagen_previa_grande.short_description = "Vista previa"
