#!/usr/bin/env python3
"""Maquetación común de las animaciones interactivas de CERTIF-CLOUD.

Añade a una animación HTML (un solo archivo, sin maquetar) la cabecera, el pie,
la franja de logos oficiales, las fuentes incrustadas y los metadatos del proyecto,
tal como se describe en CC-GUIA-Animaciones.md (apartado 4).

Uso:
    python3 -I herramientas/maquetar_animacion.py original.html \\
        --codigo CC-D3-T35-Animacion-ViajePaquete \\
        --escala 2 \\
        --detalle-tarea "servicios de red: seguridad en una VPC" \\
        [--descripcion "Texto para la etiqueta meta description"] \\
        [--salida docs/materiales/archivos/<código>.html]

    Para un área del Kit: --kit docker en lugar de --escala.

Reconstruida el 5/12/2026 a partir de la animación publicada
CC-D3-T33-Animacion-SimuladorDocker, que la aplicó por primera vez.
Los logos y las fuentes están en herramientas/recursos/.
"""
import argparse
import base64
import html
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RECURSOS = os.path.join(AQUI, 'recursos')

# --- Textos fijos: si cambian, se cambian aquí y se vuelven a maquetar las animaciones ---
ESCALAS = {
    '1': 'Escala 1 · Fundamentos de la computación en la nube',
    '2': 'Escala 2 · Redes y conectividad en la nube',
    '3': 'Escala 3 · Infraestructura, almacenamiento e IaC',
    '4': 'Escala 4 · Bases de datos y aplicaciones en la nube',
    '5': 'Escala 5 · Seguridad e IAM',
    '6': 'Escala 6 · Disponibilidad, costes y resiliencia',
}
KIT = {
    'maquinas-virtuales': 'Kit de Supervivencia · Máquinas virtuales',
    'redes': 'Kit de Supervivencia · Redes',
    'terraform': 'Kit de Supervivencia · Terraform',
    'docker': 'Kit de Supervivencia · Docker',
    'ansible': 'Kit de Supervivencia · Ansible',
}
DOMINIOS = {
    '1': ('Conceptos de la nube', 'AWS · D1 Conceptos de la nube'),
    '2': ('Seguridad y cumplimiento', 'AWS · D2 Seguridad y cumplimiento'),
    '3': ('Tecnología y servicios en la nube', 'AWS · D3 Tecnología y servicios'),
    '4': ('Facturación, precios y soporte', 'AWS · D4 Facturación, precios y soporte'),
}
TAREAS = {'1': 4, '2': 4, '3': 8, '4': 3}  # número de tareas de cada dominio del CLF-C02
LICENCIA_URL = 'https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es'
ALT_OFICIALES = ('Cofinanciado por la Unión Europea. Ministerio de Educación, Formación Profesional y '
                 'Deportes. Fondos Europeos. Gobierno de Cantabria, Consejería de Educación, Formación '
                 'Profesional y Universidades.')
MARCA = '/* ---------- Maquetación CERTIF-CLOUD ---------- */'


def b64(nombre):
    with open(os.path.join(RECURSOS, nombre), 'rb') as f:
        return base64.b64encode(f.read()).decode('ascii')


def css_comun():
    fuentes = [('Atkinson Hyperlegible', 400, 'AtkinsonHyperlegible-400.woff2'),
               ('Atkinson Hyperlegible', 700, 'AtkinsonHyperlegible-700.woff2'),
               ('JetBrains Mono', 400, 'JetBrainsMono-400.woff2'),
               ('JetBrains Mono', 600, 'JetBrainsMono-600.woff2')]
    ff = '\n'.join(
        f'@font-face{{ font-family:"{fam}"; font-style:normal; font-weight:{w}; font-display:swap; '
        f'src:url(data:font/woff2;base64,{b64(arch)}) format("woff2"); }}' for fam, w, arch in fuentes)
    # Las variables --cc-* toman las de la animación si existen y, si no, un valor propio.
    return f"""
/* Fuentes incrustadas: Atkinson Hyperlegible y JetBrains Mono, licencia SIL Open Font License 1.1 */
{ff}

{MARCA}
:root{{ --cc-mono:var(--mono, "JetBrains Mono", ui-monospace, Consolas, monospace); --cc-line:var(--line, #c5d0ce);
  --cc-muted:var(--muted, var(--ink-soft, #55686e)); --cc-ink:var(--ink, #15242a); }}
.cc-wrap{{ max-width:1240px; margin:0 auto; padding-left:20px; padding-right:20px; box-sizing:border-box; }}
.cc-band{{ background:#0f3a57; color:#fff; border-bottom:4px solid #6fc1e7; }}
.cc-band-in{{ display:flex; align-items:center; gap:16px; padding-top:12px; padding-bottom:12px; flex-wrap:wrap; }}
.cc-band .cc-logo{{ height:52px; width:auto; display:block; }}
.cc-meta{{ display:flex; flex-direction:column; gap:2px; min-width:0; flex:1 1 220px; }}
.cc-meta .cc-code{{ font-family:var(--cc-mono); font-size:.8rem; color:#bfe3f5; overflow-wrap:anywhere; }}
.cc-meta .cc-name{{ font-weight:700; font-size:1.15rem; letter-spacing:.02em; }}
.cc-meta .cc-where{{ font-size:.92rem; color:#e3f2fa; }}
.cc-ies{{ background:#fff; border-radius:10px; padding:6px 10px; display:inline-flex; }}
.cc-ies img{{ height:36px; width:auto; display:block; }}
.cc-kicker{{ display:inline-block; font-size:.8rem; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:#1d6fa5; margin:0 0 10px; }}
@media (prefers-color-scheme: dark){{ :root:not([data-theme="light"]) .cc-kicker{{ color:#6fc1e7; }} }}
:root[data-theme="dark"] .cc-kicker{{ color:#6fc1e7; }}
.cc-foot{{ border-top:1px solid var(--cc-line); margin-top:10px; }}
.cc-foot .cc-wrap{{ padding-top:18px; padding-bottom:18px; font-size:.88rem; color:var(--cc-muted); }}
.cc-foot p{{ margin:0 0 6px; max-width:90ch; }}
.cc-foot p:last-child{{ margin-bottom:0; }}
.cc-foot b{{ color:var(--cc-ink); }}
.cc-foot a{{ color:inherit; }}
.cc-ia{{ display:inline-block; border:1px solid var(--cc-line); border-radius:999px; padding:2px 10px; margin-top:4px; }}
.cc-logos{{ background:#fff; padding:14px 16px; text-align:center; border-top:1px solid #e0e0e0; }}
.cc-logos img{{ max-width:100%; height:auto; max-height:64px; }}
/* Dentro de la web (iframe): la franja de logos oficiales ya está en el pie de la página */
.embebido .cc-logos{{ display:none; }}
.embebido .cc-band-in{{ padding-top:8px; padding-bottom:8px; }}
.embebido .cc-band .cc-logo{{ height:40px; }}
@media (max-width:560px){{
  .cc-band .cc-logo{{ height:42px; }}
  .cc-ies img{{ height:24px; }}
}}
"""


def error(msg):
    print('ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def aviso(msg):
    print('AVISO: ' + msg, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('original')
    ap.add_argument('--codigo', required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--escala', choices=sorted(ESCALAS))
    g.add_argument('--kit', choices=sorted(KIT))
    ap.add_argument('--detalle-tarea', required=True, help='qué trata la tarea, p. ej. "servicios de red: seguridad en una VPC"')
    ap.add_argument('--descripcion', help='texto de la etiqueta meta description (por defecto, el primer párrafo)')
    ap.add_argument('--salida', help='archivo de salida (por defecto, <código>.html junto al original)')
    a = ap.parse_args()

    # --- código y dominio ---
    m = re.fullmatch(r'CC-D([1-4])-T(\d)(\d)-Animacion-([A-Z][A-Za-z0-9]+)', a.codigo)
    if not m:
        error('el código debe tener la forma CC-D<dominio>-T<tarea>-Animacion-<NombreEnCamelCase>')
    dom, td, tn = m.group(1), m.group(2), m.group(3)
    if td != dom:
        error(f'la tarea {td}.{tn} no es del dominio {dom}')
    if not 1 <= int(tn) <= TAREAS[dom]:
        error(f'el dominio {dom} no tiene tarea {td}.{tn}')
    dom_nombre, etiqueta_dom = DOMINIOS[dom]
    donde = ESCALAS[a.escala] if a.escala else KIT[a.kit]

    s = open(a.original, encoding='utf-8').read()
    if 'cc-band' in s or MARCA in s:
        error('el archivo ya está maquetado: hay que partir siempre del HTML original')

    # --- comprobaciones ---
    if not re.search(r'<html[^>]*\blang="es"', s):
        aviso('falta lang="es" en <html>')
    if re.search(r'(html|body)\s*\{[^}]*overflow\s*:\s*hidden', s):
        aviso('hay overflow:hidden en html o body: bloquea el desplazamiento')
    if 'prefers-reduced-motion' not in s:
        aviso('no respeta prefers-reduced-motion')

    # Quitar Google Fonts
    s = re.sub(r'\s*<link[^>]+fonts\.(googleapis|gstatic)\.com[^>]*>', '', s)
    s = re.sub(r'\s*@import\s+url\([^)]*fonts\.googleapis\.com[^)]*\);?', '', s)

    externos = []
    externos += re.findall(r'<(?:script|img|iframe|audio|video|source)\b[^>]*\bsrc\s*=\s*["\']?(?:https?:)?//[^"\'\s>]+', s)
    externos += re.findall(r'<link\b[^>]*\bhref\s*=\s*["\']?(?:https?:)?//[^"\'\s>]+', s)
    externos += re.findall(r'url\(\s*["\']?(?:https?:)?//[^)]+\)', s)
    externos += re.findall(r'@import\s+["\']?(?:https?:)?//', s)
    externos += re.findall(r'\bfetch\s*\(', s)
    if externos:
        error('quedan recursos externos:\n  ' + '\n  '.join(e[:120] for e in externos))

    # --- título y metadatos ---
    tm = re.search(r'<title>(.*?)</title>', s, re.S)
    if not tm:
        error('falta <title>')
    titulo = html.unescape(tm.group(1).strip())
    s = s.replace(tm.group(0), f'<title>{html.escape(titulo, quote=False)} · CERTIF-CLOUD</title>', 1)
    desc = a.descripcion
    if not desc:
        pm = re.search(r'<h1[^>]*>.*?</h1>\s*<p[^>]*>(.*?)</p>', s, re.S)
        desc = html.unescape(re.sub(r'<[^>]+>', '', pm.group(1)).strip()) if pm else titulo
    desc = 'Animación interactiva: ' + desc
    s = re.sub(r'\s*<meta name="(author|description|generator)"[^>]*>', '', s)
    meta = (f'\n<meta name="author" content="CERTIF-CLOUD">'
            f'\n<meta name="description" content="{html.escape(desc)} Proyecto CERTIF-CLOUD, 2.º ASIR.">'
            f'\n<meta name="cc-codigo" content="{a.codigo}">')
    s = s.replace(f'<title>{html.escape(titulo, quote=False)} · CERTIF-CLOUD</title>',
                  f'<title>{html.escape(titulo, quote=False)} · CERTIF-CLOUD</title>' + meta, 1)

    # --- estilos: al final del último <style> de <head> ---
    head_end = s.index('</head>')
    st_end = s.rfind('</style>', 0, head_end)
    if st_end == -1:
        s = s[:head_end] + '<style>' + css_comun() + '</style>\n' + s[head_end:]
    else:
        s = s[:st_end] + css_comun() + s[st_end:]

    # --- cabecera ---
    banda = f"""<script>try{{ if (window.self !== window.top) document.documentElement.classList.add("embebido"); }}catch(e){{ document.documentElement.classList.add("embebido"); }}</script>

<div class="cc-band" role="banner">
  <div class="cc-wrap cc-band-in">
    <img class="cc-logo" src="data:image/png;base64,{b64('logo-certif-cloud-blanco.png')}" alt="CERTIF-CLOUD">
    <div class="cc-meta"><span class="cc-name">CERTIF-CLOUD</span><span class="cc-where">{donde} · 2.º&nbsp;ASIR</span><span class="cc-code">{a.codigo}</span></div>
    <span class="cc-ies"><img src="data:image/png;base64,{b64('logo-ies.png')}" alt="IES Miguel Herrero Pereda"></span>
  </div>
</div>
"""
    bm = re.search(r'<body[^>]*>', s)
    s = s[:bm.end()] + '\n' + banda + s[bm.end():].lstrip('\n')

    # --- kicker antes del primer <h1> ---
    hm = re.search(r'<h1\b', s)
    if not hm:
        error('falta el <h1> con el título')
    ini_linea = s.rfind('\n', 0, hm.start()) + 1
    sangria = s[ini_linea:hm.start()] if not s[ini_linea:hm.start()].strip() else ''
    s = s[:hm.start()] + '<p class="cc-kicker">Animación interactiva</p>\n' + sangria + s[hm.start():]

    # --- pie: antes de los <script> finales del <body> ---
    pie = f"""
<footer class="cc-foot">
  <div class="cc-wrap">
    <p><b>{a.codigo}</b> · Animación interactiva · {donde} · 2.º CFGS ASIR</p>
    <p>AWS Certified Cloud Practitioner (CLF-C02): Dominio {dom} · {dom_nombre} · Tarea {td}.{tn} ({html.escape(a.detalle_tarea)}).</p>
    <p>Proyecto de innovación CERTIF-CLOUD · IES Miguel Herrero Pereda (Torrelavega) · Licencia <a href="{LICENCIA_URL}" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>. Los logotipos pertenecen a sus titulares y no están incluidos en la licencia.</p>
    <p><span class="cc-ia">Elaborado con apoyo de IA generativa y revisado por el profesorado.</span></p>
  </div>
  <div class="cc-logos"><img src="data:image/png;base64,{b64('logos-oficiales.png')}" alt="{ALT_OFICIALES}"></div>
</footer>
"""
    fin = s.rindex('</body>')
    pos = fin
    while True:
        cola = s[:pos].rstrip()
        if cola.endswith('</script>'):
            ini = cola.rfind('<script')
            pos = ini
        else:
            pos = len(cola)
            break
    s = s[:pos].rstrip('\n') + '\n' + pie + '\n' + s[pos:].lstrip('\n')

    salida = a.salida or os.path.join(os.path.dirname(os.path.abspath(a.original)), a.codigo + '.html')
    with open(salida, 'w', encoding='utf-8') as f:
        f.write(s)
    print(f'Maquetada: {salida}')

    # --- ficha y fila del catálogo ---
    titulo_yaml = f'"{titulo}"' if (':' in titulo or titulo.startswith('¿')) else titulo
    tarea = f'{td}.{tn}'
    if a.escala:
        sitio = f'escala: {a.escala}'
        mods = 'modulos: [CN]              # completar con los módulos en los que se usa\nra: {CN: RA?}\nce: {CN: [?]}'
        tags = f'  - Módulo · CN\n  - {etiqueta_dom}'
        fila_donde = f'Escala {a.escala}'
    else:
        sitio = f'escala: kit\nkit: {a.kit}'
        mods = 'modulos: []\nra: {}\nce: {}'
        tags = f'  - {etiqueta_dom}'
        fila_donde = KIT[a.kit].replace('Kit de Supervivencia', 'Kit')
    print(f"""
--- Ficha para docs/materiales/{a.codigo}.md ---
---
# Ficha del material
id: {a.codigo}
titulo: {titulo_yaml}
tipo: animacion
{sitio}
{mods}
dominios_aws: [D{dom}]
tareas_aws: ["{tarea}"]
dominios_az900: []
estado: validado
ia_generativa: true
licencia: CC BY-NC-SA 4.0
tags:
{tags}
---

--- Fila para docs/recursos.md ---
| [{titulo}](materiales/{a.codigo}.md) | Animación interactiva | {fila_donde} |""")


if __name__ == '__main__':
    main()
