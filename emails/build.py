import json, urllib.parse, pathlib

SITE = "https://productovivo.com"
LOGO = SITE + "/email/logo-rojo.png"
RED = "#DA3A1E"
INK = "#1E1B18"
TEXT = "#333333"
WA = "https://wa.me/523332507358?text="


def wa(msg):
    return WA + urllib.parse.quote(msg)


def doc(title, preview, rows):
    body = "".join(rows)
    return (
        '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{title}</title>"
        "<style>body{margin:0;padding:0;-webkit-text-size-adjust:100%}table{border-collapse:collapse}img{border:0;display:block}"
        "@media (max-width:600px){.col-50{display:block!important;width:100%!important;max-width:100%!important}}</style>"
        "</head>"
        '<body style="margin:0;padding:0;background-color:#FFFFFF;font-family:Arial, Helvetica, sans-serif;">'
        f'<div style="display:none;max-height:0;overflow:hidden;">{preview}</div>'
        '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" style="padding-top:0px;padding-right:10px;padding-bottom:0px;padding-left:10px;">'
        '<table role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" style="max-width:600px;width:100%;background-color:#FFFFFF;">'
        f"{body}</table></td></tr></table></body></html>"
    )


def header():
    return (
        '<tr><td data-role="logo" style="padding-top:28px;padding-right:40px;padding-bottom:20px;padding-left:40px;text-align:center;">'
        f'<img src="{LOGO}" alt="Producto Vivo" width="90" style="width:90px;height:auto;display:block;margin:0 auto;"></td></tr>'
    )


def hero(img, alt):
    return (
        '<tr><td data-role="hero-image" style="padding-top:0px;padding-right:0px;padding-bottom:0px;padding-left:0px;">'
        f'<img src="{SITE}/productos/{img}" alt="{alt}" width="600" style="width:600px;max-width:100%;height:auto;display:block;"></td></tr>'
    )


def p(text, extra=""):
    return f'<p data-role="body-text" style="margin:0 0 16px;font-size:16px;line-height:1.7;color:{TEXT};{extra}">{text}</p>'


def button(label, href):
    return (
        '<table role="presentation" align="center" cellspacing="0" cellpadding="0" border="0" style="margin:24px auto 8px;"><tr>'
        f'<td data-role="cta-primary" align="center" style="background-color:{RED};border-radius:999px;padding-top:14px;padding-right:28px;padding-bottom:14px;padding-left:28px;width:50%;">'
        f'<a href="{href}" target="_blank" style="font-family:Arial, Helvetica, sans-serif;font-size:16px;font-weight:bold;color:#FFFFFF;text-decoration:none;">{label}</a></td></tr></table>'
    )


def block(h1, paras, btn=None, top=32, bottom=32, level="h1"):
    size = "30px" if level == "h1" else "22px"
    inner = f'<{level} data-role="headline" style="margin:0 0 16px;font-family:Arial, Helvetica, sans-serif;font-size:{size};line-height:1.2;color:{INK};text-align:center;">{h1}</{level}>'
    inner += "".join(paras)
    if btn:
        inner += button(*btn)
    return f'<tr><td style="padding-top:{top}px;padding-right:40px;padding-bottom:{bottom}px;padding-left:40px;text-align:center;">{inner}</td></tr>'


def two_cols(a, b, bg="#FBF8F3"):
    def col(t, x, pad):
        return (
            f'<td width="50%" class="col-50" valign="top" style="padding-top:20px;padding-right:{pad[0]}px;padding-bottom:20px;padding-left:{pad[1]}px;text-align:center;">'
            f'<h3 style="margin:0 0 8px;font-family:Arial, Helvetica, sans-serif;font-size:18px;line-height:1.3;color:{INK};text-align:center;">{t}</h3>'
            f'<p style="margin:0;font-size:15px;line-height:1.7;color:{TEXT};text-align:center;">{x}</p></td>'
        )
    return (
        f'<tr><td style="background-color:{bg};padding-top:8px;padding-right:30px;padding-bottom:8px;padding-left:30px;">'
        '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr>'
        + col(*a, (12, 0)) + col(*b, (0, 12)) +
        "</tr></table></td></tr>"
    )


def line(label, amount, top=4, bottom=4, bold=False):
    w = "font-weight:bold;" if bold else ""
    return (
        f'<tr><td style="padding-top:{top}px;padding-right:40px;padding-bottom:{bottom}px;padding-left:40px;">'
        '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr>'
        f'<td width="70%" valign="top" style="padding-top:0px;padding-right:0px;padding-bottom:0px;padding-left:0px;"><p style="margin:0;font-size:15px;line-height:1.6;color:{TEXT};{w}">{label}</p></td>'
        f'<td width="30%" valign="top" style="padding-top:0px;padding-right:0px;padding-bottom:0px;padding-left:0px;text-align:right;"><p style="margin:0;font-size:15px;line-height:1.6;color:{TEXT};text-align:right;{w}">{amount}</p></td>'
        "</tr></table></td></tr>"
    )


def divider():
    return (
        '<tr><td style="padding-top:6px;padding-right:40px;padding-bottom:6px;padding-left:40px;">'
        '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" data-role="divider"><tr><td style="border-top:1px solid #E4DDD2;font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>'
    )


def signoff(text):
    return (
        '<tr><td style="padding-top:8px;padding-right:40px;padding-bottom:36px;padding-left:40px;text-align:center;">'
        + p(text, "text-align:center;margin:0;") + "</td></tr>"
    )


def footer():
    s = "margin:0 0 8px;font-family:Arial, Helvetica, sans-serif;font-size:12px;line-height:1.6;color:#555555;text-align:center;"
    return (
        '<tr><td style="background-color:#F4F4F4;padding-top:32px;padding-right:40px;padding-bottom:32px;padding-left:40px;text-align:center;">'
        f'<img data-role="footer-logo" src="{LOGO}" alt="Producto Vivo" width="60" style="width:60px;height:auto;display:block;margin:0 auto 16px;">'
        f'<p data-role="address" style="{s}">Producto Vivo, Av. Tepeyac 4187, 45050 Zapopan, Jalisco, México</p>'
        f'<p style="{s}">WhatsApp 33 3250 7358 · hola@productovivo.com</p>'
        f'<p data-role="copyright" style="{s}">&copy; 2026 Producto Vivo</p>'
        f'<p data-role="unsubscribe" style="{s}margin:0;"><a href="{{{{ unsubscribe }}}}" style="text-decoration:none;"><span style="color:#555555;text-decoration:underline;">Darme de baja</span></a></p>'
        "</td></tr>"
    )


HOLA = 'Hola{% if contact.FIRSTNAME %} {{ contact.FIRSTNAME }}{% endif %},'
LINK = f'<a href="{SITE}/#productos" style="color:{RED};text-decoration:underline;">productovivo.com</a>'

emails = {}

emails["casa-1"] = dict(
    name="Bienvenida Casa 1 · Bienvenido",
    subject="Bienvenido a Producto Vivo",
    preview="Comida artesanal directo del productor, con envío a todo México. Así puedes pedir.",
    rows=[
        header(),
        hero("longaniza.jpg", "Longaniza de Valladolid ahumándose con leña"),
        block("Gracias por suscribirte", [
            p(f"{HOLA} en Producto Vivo compramos directo a quienes hacen la comida. Hoy tenemos longaniza de Valladolid, recados de Hunukú, salsa de habanero confitado y queso Edam, y enviamos a todo México."),
            p("Te vamos a escribir poco: recetas, temporadas y avisos de envío.", "margin:0;"),
        ]),
        two_cols(("Cómo pedir", "Responde este correo o escríbenos por WhatsApp al 33 3250 7358."),
                 ("Envío gratis", "A todo México desde 5 paquetes de longaniza.")),
        block("Conoce los productos", [p(f"Precios, presentaciones y fotos en {LINK}.", "margin:0;")],
              btn=("Ver productos", f"{SITE}/#productos"), level="h2"),
        signoff("Gracias por estar aquí,<br>Marco, Producto Vivo"),
        footer(),
    ],
)

emails["casa-2"] = dict(
    name="Bienvenida Casa 2 · Doña Trini",
    subject="100 años de longaniza ahumada con leña",
    preview="Doña Trini y su hija Addy siguen la receta que su papá empezó en 1924 en Valladolid.",
    rows=[
        header(),
        hero("longaniza.jpg", "Tiras de longaniza colgadas sobre el fuego de leña"),
        block("La receta de Doña Trini", [
            p(f"{HOLA} la longaniza que vendemos la hace Trinidad Pérez Valdez, Doña Trini, en el barrio de Sisal, en Valladolid. Sigue la receta que su papá, Don Ernesto Pérez, empezó en 1924, y hoy la prepara con su hija Addy."),
            p("Usan carne limpia y grasa de cerdo, muelen ellas mismas los ingredientes y la ahúman de 3 a 4 horas con leña en horno de piedra.", "margin:0;"),
        ]),
        two_cols(("Tradicional", "El sabor de siempre, ahumado con leña. $400 por kg."),
                 ("Enchilada", "La misma receta con más chile. $450 por kg.")),
        block("¿Cómo se come?", [
            p("Dorada en sartén, en tacos o con huevo. Viene en paquetes de 10 tiras al vacío, 2.5 kg.", "margin:0;"),
        ], btn=("Pedir longaniza", wa("Hola, me interesa pedir longaniza de Valladolid.")), level="h2"),
        signoff("Buen provecho,<br>Marco, Producto Vivo"),
        footer(),
    ],
)

emails["casa-3"] = dict(
    name="Bienvenida Casa 3 · Cómo pedir",
    subject="Envío gratis desde 5 paquetes",
    preview="Express de 1 a 3 días a todo México. Gratis desde 5 paquetes de longaniza.",
    rows=[
        header(),
        block("Envío gratis desde 5 paquetes", [
            p(f"{HOLA} la longaniza viaja por DHL express y llega en 1 a 3 días a la sucursal DHL más cercana. Enviamos de lunes a miércoles."),
            p("Esto cuesta el envío según tu pedido:", "margin:0;"),
        ], bottom=12),
        line("1 paquete · 2.5 kg", "$490", top=8),
        line("2 paquetes · 5 kg", "$690"),
        line("3 paquetes · 7.5 kg", "$950"),
        line("4 paquetes · 10 kg", "$950"),
        divider(),
        line("5 paquetes o más", "Gratis", top=4, bottom=24, bold=True),
        two_cols(("Guadalajara y CDMX", "Entrega a domicilio de $50 a $100 según tu zona. Sin costo desde $2,000."),
                 ("Para pedir", "Responde este correo o escríbenos por WhatsApp. Te confirmamos total y fecha.")),
        block("¿Armamos tu pedido?", [p("Dinos qué productos y cuántos paquetes quieres.", "margin:0;")],
              btn=("Pedir por WhatsApp", wa("Hola, quiero hacer un pedido.")), level="h2"),
        signoff("Aquí estamos,<br>Marco, Producto Vivo"),
        footer(),
    ],
)

emails["negocio-1"] = dict(
    name="Bienvenida Negocio 1 · Lista de precios",
    subject="Tu lista de precios de Producto Vivo",
    preview="Longaniza de Valladolid, recados de Hunukú, queso Edam y salsa de habanero. Precios y envíos.",
    rows=[
        header(),
        block("Lista de precios", [
            p(f"{HOLA} gracias por tu interés{{% if contact.EMPRESA %}} de parte de {{{{ contact.EMPRESA }}}}{{% endif %}}. Estos son nuestros precios actuales, con IVA incluido."),
        ], bottom=8),
        line("Longaniza de Valladolid tradicional · 10 tiras, 2.5 kg", "$1,000", top=8),
        line("Longaniza de Valladolid enchilada · 10 tiras, 2.5 kg", "$1,125"),
        divider(),
        line("Queso Edam · bola de 1.5 kg", "$850"),
        line("Queso Edam · caja de 6 bolas", "$4,500"),
        divider(),
        line("Recado rojo de Hunukú · 1 kg", "$350"),
        line("Recado negro de Hunukú · 1 kg", "$480"),
        line("Recado blanco de Hunukú · 1 kg", "$400"),
        divider(),
        line("Salsa de habanero confitado · 250 ml", "$175", bottom=24),
        two_cols(("Envíos", "Longaniza por DHL express, 1 a 3 días. Gratis a todo México desde 5 paquetes."),
                 ("Volumen", "Para pedidos grandes o entregas recurrentes te hacemos precio especial.")),
        block("Para pedir o cotizar", [p("Responde este correo con tu pedido o escríbenos por WhatsApp al 33 3250 7358.", "margin:0;")],
              btn=("Pedir por WhatsApp", wa("Hola, quiero hacer un pedido para mi negocio.")), level="h2"),
        signoff("Gracias,<br>Marco, Producto Vivo"),
        footer(),
    ],
)

emails["negocio-2"] = dict(
    name="Bienvenida Negocio 2 · Muestras",
    subject="¿Te mando muestras para tu cocina?",
    preview="Prueba la longaniza, los recados y el queso antes de hacer tu primer pedido.",
    rows=[
        header(),
        hero("recado-rojo.jpg", "Recado rojo de Hunukú en un plato blanco"),
        block("Pruébalos en tu cocina", [
            p(f"{HOLA} hace unos días te mandamos nuestra lista de precios. Si quieres probar los productos antes de pedir, te mandamos muestras."),
            p("Responde este correo con la dirección de entrega y los productos que te interesan, y lo coordinamos.", "margin:0;"),
        ], btn=("Pedir muestras", wa("Hola, me interesan muestras para mi negocio.")), level="h1"),
        two_cols(("Longaniza", "Ahumada con leña en Valladolid, receta de 1924."),
                 ("Recados", "Rojo, negro y blanco, hechos en Hunukú.")),
        signoff("Quedo atento,<br>Marco, Producto Vivo"),
        footer(),
    ],
)

out = pathlib.Path(__file__).parent
for k, e in emails.items():
    html = doc(e["subject"], e["preview"], e["rows"])
    (out / f"{k}.html").write_text(html)
    e["html_file"] = f"{k}.html"
    e["kb"] = round(len(html.encode()) / 1024, 1)
    del e["rows"]
(out / "emails.json").write_text(json.dumps(emails, ensure_ascii=False, indent=1))
print(json.dumps(emails, ensure_ascii=False, indent=1))
