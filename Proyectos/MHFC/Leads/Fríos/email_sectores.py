"""Genera los emails de outreach a reformas, placas solares y fincas de bodas.

Uso:
    python3 email_sectores.py entrada.json salida.json

entrada.json es una lista de objetos {"to", "nombre", "sector"} con sector
en "reformas", "placas" o "fincas". La salida añade subject, body (texto
plano) y html (versión con diseño) a cada uno.

Reglas de José: nada de dos puntos ni guiones en el texto visible.
"""
import html
import json
import sys
import urllib.parse

WA = "34603167170"  # WhatsApp público de MHFC (el de la web)

SECTORES = {
    "reformas": {
        "intro": "Ayudamos a empresas de reformas a conseguir clientes que de verdad quieren reformar su cocina o su baño, con anuncios en Facebook e Instagram.",
        "filtro": "Cada contacto se filtra por presupuesto y fecha antes de llegar a vosotros, y recibe respuesta por WhatsApp en menos de un minuto. Así no perdéis tiempo en visitas a curiosos.",
        "pasos": ["Anuncio", "Filtro", "WhatsApp en 1 minuto", "Visita en casa"],
    },
    "placas": {
        "intro": "Ayudamos a instaladoras de placas solares a conseguir clientes nuevos cada mes con anuncios en Facebook e Instagram.",
        "filtro": "Cada contacto se filtra antes de llegar a vuestro equipo (vivienda propia, tejado y factura de luz) y recibe respuesta por WhatsApp en menos de un minuto.",
        "pasos": ["Anuncio", "Filtro", "WhatsApp en 1 minuto", "Visita técnica"],
    },
    "fincas": {
        "intro": "Ayudamos a fincas de bodas a llenar la agenda de visitas con parejas que ya tienen fecha y presupuesto, con anuncios en Instagram y Facebook.",
        "filtro": "Cada pareja se filtra antes de llegar a vosotros y recibe respuesta por WhatsApp en menos de un minuto.",
        "pasos": ["Anuncio", "Filtro", "WhatsApp en 1 minuto", "Visita a la finca"],
    },
}


def plano(n, s):
    return (
        f"Hola, equipo de {n}.\n\n"
        f"Soy José, de MHFC. {s['intro']}\n\n"
        f"{s['filtro']}\n\n"
        f"Si queréis, os preparo un vídeo corto explicando cómo lo haríamos en {n}. ¿Os lo mando?\n\n"
        "Basta con responder a este email con un sí, o escribirme por WhatsApp al 603 167 170.\n\n"
        "Un saludo,\nJosé Martínez\nMHFC, captación de clientes\nmhfcleads.com\n\n"
        "Si no os interesa, respondedme «no» y no os vuelvo a escribir."
    )


def rico(n, s):
    e = html.escape
    wa_txt = f"Hola José, he visto tu email. Mándame el vídeo para {n}."
    wa_url = f"https://wa.me/{WA}?text={urllib.parse.quote(wa_txt)}"
    pasos = "".join(
        f'<td align="center" width="25%" valign="top" style="padding:0 3px;">'
        f'<div style="background:{"#F26A1E" if i == 3 else "#F3F5F9"};color:{"#ffffff" if i == 3 else "#0B1F3A"};'
        f'border-radius:10px;padding:10px 6px;font-size:12px;font-weight:600;line-height:1.3;">'
        f'<div style="font-size:11px;opacity:.7;margin-bottom:2px;">{i + 1}</div>{e(p)}</div></td>'
        for i, p in enumerate(s["pasos"])
    )
    return f"""<!doctype html><html><body style="margin:0;padding:0;background:#EEF1F6;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EEF1F6;padding:24px 12px;">
<tr><td align="center">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff;border-radius:16px;overflow:hidden;font-family:Helvetica,Arial,sans-serif;color:#1B2A41;">
<tr><td style="background:#0B1F3A;padding:18px 28px;">
<span style="display:inline-block;background:#F26A1E;color:#fff;font-weight:800;font-size:14px;border-radius:6px;padding:4px 8px;">MHFC</span>
<span style="color:#C9D3E3;font-size:13px;padding-left:10px;">Captación de clientes</span>
</td></tr>
<tr><td style="padding:28px 28px 8px;font-size:15px;line-height:1.6;">
<p style="margin:0 0 14px;">Hola, equipo de <b>{e(n)}</b>.</p>
<p style="margin:0 0 14px;">Soy José, de MHFC. {e(s['intro'])}</p>
<p style="margin:0 0 18px;">{e(s['filtro'])}</p>
</td></tr>
<tr><td style="padding:0 25px 8px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{pasos}</tr></table>
</td></tr>
<tr><td style="padding:18px 28px 6px;font-size:15px;line-height:1.6;">
<p style="margin:0 0 18px;">Si queréis, os preparo un <b>vídeo corto</b> explicando cómo lo haríamos en {e(n)}. ¿Os lo mando?</p>
<a href="{e(wa_url)}" style="display:inline-block;background:#F26A1E;color:#ffffff;text-decoration:none;font-weight:700;font-size:15px;border-radius:10px;padding:13px 22px;">Sí, mándame el vídeo</a>
<p style="margin:12px 0 0;font-size:13px;color:#5B6B82;">O responded a este email con un sí.</p>
</td></tr>
<tr><td style="padding:22px 28px 26px;font-size:14px;line-height:1.5;">
<p style="margin:0;">Un saludo,<br><b>José Martínez</b><br><span style="color:#5B6B82;">MHFC, captación de clientes</span><br>
<a href="https://mhfcleads.com" style="color:#F26A1E;text-decoration:none;">mhfcleads.com</a></p>
</td></tr>
<tr><td style="background:#F7F8FB;padding:14px 28px;font-size:12px;color:#8592A6;line-height:1.5;">
Si no os interesa, respondedme «no» y no os vuelvo a escribir.
</td></tr>
</table></td></tr></table></body></html>"""


def main():
    entrada = json.load(open(sys.argv[1], encoding="utf-8"))
    salida = []
    for i, r in enumerate(entrada, 1):
        s = SECTORES[r["sector"]]
        n = r["nombre"]
        salida.append({**r, "n": i, "subject": f"Una idea para {n}", "body": plano(n, s), "html": rico(n, s)})
    json.dump(salida, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
