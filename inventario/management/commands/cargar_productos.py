from django.core.management.base import BaseCommand

from inventario.models import Producto


class Command(BaseCommand):
    help = "Carga productos Nike de ejemplo para revisar en la página pública y en el admin."

    def handle(self, *args, **options):
        productos = [
            {
                "codigo": "NIKE-AF1-07",
                "nombre": "Nike Air Force 1 '07",
                "categoria": Producto.CALZADO,
                "precio": "115.00",
                "descripcion": "Icono urbano con cuero resistente, silueta limpia y amortiguación Nike Air.",
                "imagen_url": "https://static.nike.com/a/images/t_web_pdp_535_v2/f_auto%2Cu_9ddf04c7-2a9a-4d76-add1-d15af8f0263d%2Cc_scale%2Cfl_relative%2Cw_1.0%2Ch_1.0%2Cfl_layer_apply/350e7f3a-979a-402b-9396-a8a998dd76ab/AIR%2BFORCE%2B1%2B%2707.png",
                "enlace_oficial": "https://www.nike.com/t/air-force-1-07-mens-shoes-jBrhbr/CT2302-100",
            },
            {
                "codigo": "NIKE-AM-DN",
                "nombre": "Nike Air Max Dn",
                "categoria": Producto.CALZADO,
                "precio": "170.00",
                "descripcion": "Modelo futurista con tecnología Dynamic Air para una pisada reactiva.",
                "imagen_url": "https://static.nike.com/a/images/t_web_pdp_535_v2/f_auto/e5f0592b-1a81-4822-883e-09ca3b55f41d/AIR%2BMAX%2BDN.png",
                "enlace_oficial": "https://www.nike.com/us/es/t/tenis-air-max-dn-zPC01x",
            },
            {
                "codigo": "NIKE-AJ1-LOW",
                "nombre": "Air Jordan 1 Low",
                "categoria": Producto.CALZADO,
                "precio": "115.00",
                "descripcion": "Silueta inspirada en el original de 1985, con cuero premium y estilo streetwear.",
                "imagen_url": "https://static.nike.com/a/images/t_web_pdp_936_v2/f_auto%2Cu_126ab356-44d8-4a06-89b4-fcdcc8df0245%2Cc_scale%2Cfl_relative%2Cw_1.0%2Ch_1.0%2Cfl_layer_apply/38364157-29a7-44c2-9f96-9ff4c1813db5/AIR%2BJORDAN%2B1%2BLOW.png",
                "enlace_oficial": "https://www.nike.com/t/air-jordan-1-low-mens-shoes-z3Tl2VeJ",
            },
            {
                "codigo": "NIKE-DUNK-LOW",
                "nombre": "Nike Dunk Low",
                "categoria": Producto.CALZADO,
                "precio": "120.00",
                "descripcion": "Clásico de perfil bajo con estética retro, cuero brillante y estilo casual.",
                "imagen_url": "https://static.nike.com/a/images/t_web_pdp_535_v2/f_auto%2Cu_9ddf04c7-2a9a-4d76-add1-d15af8f0263d%2Cc_scale%2Cfl_relative%2Cw_1.0%2Ch_1.0%2Cfl_layer_apply/af53d53d-561f-450a-a483-70a7ceee380f/W%2BNIKE%2BDUNK%2BLOW.png",
                "enlace_oficial": "https://www.nike.com/t/nike-dunk-low-ppQwKZ/DD1503-101",
            },
        ]

        for data in productos:
            Producto.objects.update_or_create(codigo=data["codigo"], defaults=data)

        self.stdout.write(self.style.SUCCESS("Productos Nike cargados correctamente."))
