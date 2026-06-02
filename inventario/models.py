from django.db import models


class Producto(models.Model):
    ELECTRONICA = "electronica"
    COMPUTACION = "computacion"
    ACCESORIOS = "accesorios"
    AUDIO = "audio"
    CALZADO = "calzado"

    CATEGORIAS = [
        (ELECTRONICA, "Electrónica"),
        (COMPUTACION, "Computación"),
        (ACCESORIOS, "Accesorios"),
        (AUDIO, "Audio"),
        (CALZADO, "Calzado deportivo"),
    ]

    codigo = models.CharField(max_length=30, unique=True, verbose_name="Código")
    nombre = models.CharField(max_length=120, verbose_name="Nombre")
    categoria = models.CharField(
        max_length=30,
        choices=CATEGORIAS,
        default=CALZADO,
        verbose_name="Categoría",
    )
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    descripcion = models.TextField(verbose_name="Descripción")
    imagen_url = models.URLField(
        max_length=900,
        blank=True,
        verbose_name="URL de imagen",
    )
    enlace_oficial = models.URLField(
        max_length=500,
        blank=True,
        verbose_name="Enlace oficial",
    )
    destacado = models.BooleanField(default=True, verbose_name="Destacado")
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación",
    )

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
