from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Producto",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("codigo", models.CharField(max_length=30, unique=True, verbose_name="Código")),
                ("nombre", models.CharField(max_length=120, verbose_name="Nombre")),
                (
                    "categoria",
                    models.CharField(
                        choices=[
                            ("electronica", "Electrónica"),
                            ("computacion", "Computación"),
                            ("accesorios", "Accesorios"),
                            ("audio", "Audio"),
                            ("calzado", "Calzado deportivo"),
                        ],
                        default="calzado",
                        max_length=30,
                        verbose_name="Categoría",
                    ),
                ),
                ("precio", models.DecimalField(decimal_places=2, max_digits=10, verbose_name="Precio")),
                ("descripcion", models.TextField(verbose_name="Descripción")),
                ("imagen_url", models.URLField(blank=True, max_length=900, verbose_name="URL de imagen")),
                ("enlace_oficial", models.URLField(blank=True, max_length=500, verbose_name="Enlace oficial")),
                ("destacado", models.BooleanField(default=True, verbose_name="Destacado")),
                ("fecha_creacion", models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")),
            ],
            options={
                "verbose_name": "Producto",
                "verbose_name_plural": "Productos",
                "ordering": ["nombre"],
            },
        ),
    ]
