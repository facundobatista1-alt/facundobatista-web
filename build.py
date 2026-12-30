#!/usr/bin/env python3
"""Genera el sitio estático de facundobatista.com.ar en ./public"""
import json, os, shutil, html
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "public"
CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
DOMAIN = CFG["domain"].rstrip("/")

def esc(s): return html.escape(s, quote=True)

def buy_href():
    return "/comprar/"

ICONS = {
 "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zm0 4.7a5.1 5.1 0 1 0 0 10.2 5.1 5.1 0 0 0 0-10.2zm0 8.4a3.3 3.3 0 1 1 0-6.6 3.3 3.3 0 0 1 0 6.6zm5.3-9.8a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>',
 "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.6 5.82A4.28 4.28 0 0 1 15.54 3h-3.09v12.4a2.59 2.59 0 0 1-2.59 2.5c-1.42 0-2.6-1.16-2.6-2.6 0-1.72 1.66-3.01 3.37-2.48V9.66c-3.45-.46-6.47 2.22-6.47 5.64 0 3.33 2.76 5.7 5.69 5.7 3.14 0 5.69-2.55 5.69-5.7V9.01a7.35 7.35 0 0 0 4.3 1.38V7.3s-1.88.09-3.24-1.48z"/></svg>',
 "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1-5.8 3.1z"/></svg>',
 "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7.1V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg>',
}

NAV = [("/", "Inicio"), ("/productos/libro-libertad/", "El libro"), ("/leer-gratis/", "Leé gratis"),
       ("/videos/", "Videos"), ("/sobre-el-autor/", "Sobre el autor"), ("/contacto/", "Contacto")]

def social_links(cls="redes"):
    items = []
    for s in CFG["socials"]:
        items.append(f'<a class="red" href="{esc(s["url"])}" target="_blank" rel="noopener">{ICONS[s["key"]]}<span>{esc(s["label"])}</span></a>')
    return f'<div class="{cls}">' + "".join(items) + "</div>"

def page(path, title, description, body, jsonld=None, og_image="/img/libro-1.jpg", active=None):
    url = DOMAIN + path
    nav = "".join(f'<a href="{h}"{" class=\"on\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    verif = f'<meta name="google-site-verification" content="{CFG["google_verification"]}">' if CFG.get("google_verification") else ""
    doc = f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
{verif}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Libertad — Facundo Batista">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Lora:ital,wght@0,500;0,700;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/estilos.css">
{ld}
</head>
<body>
<div class="barra">📦 Envío incluido a todo el país · Pagá con Mercado Pago</div>
<header class="top">
  <a class="marca" href="/">Facundo Batista</a>
  <button class="menu-btn" aria-label="Abrir menú" onclick="document.body.classList.toggle('menu-abierto')"><span></span><span></span><span></span></button>
  <nav class="menu">{nav}<a class="btn btn-chico" href="{buy_href()}">Comprar</a></nav>
</header>
<main>
{body}
</main>
<footer class="pie">
  <div class="pie-in">
    <div>
      <p class="marca">Facundo Batista</p>
      <p>Autor de <em>Libertad</em>, ensayo filosófico (2026).</p>
      <p><a href="mailto:{CFG['email']}">{CFG['email']}</a></p>
    </div>
    <div>
      <p class="pie-tit">Redes</p>
      {social_links("redes redes-pie")}
    </div>
  </div>
  <p class="copy">© 2026 Facundo Batista · San Justo, Buenos Aires</p>
</footer>
</body>
</html>
"""
    dest = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    if path.endswith(".html"):
        dest = OUT / path.strip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding="utf-8")

# ---------- datos estructurados ----------
PERSON = {"@type": "Person", "@id": DOMAIN + "/sobre-el-autor/#autor", "name": "Facundo Batista",
          "url": DOMAIN + "/sobre-el-autor/",
          "homeLocation": {"@type": "Place", "name": "San Justo, La Matanza, Buenos Aires, Argentina"},
          "sameAs": [s["url"] for s in CFG["socials"]]}
BOOK = {"@type": "Book", "@id": DOMAIN + "/productos/libro-libertad/#libro", "name": "Libertad",
        "author": {"@id": PERSON["@id"]}, "isbn": "978-631-01-9393-9", "numberOfPages": 174,
        "inLanguage": "es", "datePublished": "2026-11", "bookFormat": "https://schema.org/Paperback",
        "genre": "Ensayo filosófico; filosofía política", "publisher": {"@type": "Person", "name": "Facundo Batista"},
        "url": DOMAIN + "/productos/libro-libertad/", "image": DOMAIN + "/img/libro-1.jpg",
        "description": "Ensayo filosófico de Facundo Batista sobre qué significa ser libre: el deseo, el dinero, la necesidad, la pertenencia, el poder y las instituciones.",
        "offers": {"@type": "Offer", "price": str(CFG["price"]), "priceCurrency": "ARS",
                   "availability": "https://schema.org/InStock", "url": DOMAIN + "/comprar/"}}

def ld(*items): return {"@context": "https://schema.org", "@graph": list(items)}

PRICE = CFG["price_label"]
YT_EMBED = '<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/videoseries?list=UU' + CFG["youtube_channel_id"][2:] + '" title="Últimos videos de Facundo Batista en YouTube" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'

buy_box = f"""
<div class="compra">
  <p class="precio">{PRICE}</p><p class="precio-nota">{esc(CFG.get("price_note",""))}</p>
  <a class="btn" href="{buy_href()}">Comprar el libro</a>
  <p class="nota">Pagás con Mercado Pago · Envío incluido a todo el país</p>
</div>"""

# ---------- INICIO ----------
home = f"""
<section class="hero">
  <div class="hero-txt">
    <span class="pill">Nuevo libro</span>
    <h1>¿Qué significa ser libre?</h1>
    <p><em>Libertad</em>, un ensayo de Facundo Batista sobre las cadenas que deciden por nosotros, incluso cuando nadie parece obligarnos.</p>
    <div class="acciones"><a class="btn" href="{buy_href()}">Comprar el libro</a><a class="btn btn-sec" href="/leer-gratis/">Leé gratis el comienzo</a></div>
  </div>
  <div class="hero-img"><img src="/img/libro-1.jpg" alt="Tapa del libro Libertad, de Facundo Batista" width="1024" height="1024"></div>
</section>

<section class="caja crema">
  <h2>Sobre Libertad</h2>
  <p><em>Libertad</em> es un ensayo filosófico de Facundo Batista (primera edición, noviembre de 2026; 174 páginas). A partir de escenas cotidianas, se pregunta cuánto margen tenemos para elegir frente al hambre, el dinero, la pertenencia y la obediencia política.</p>
  <p>Podés leer gratis el prólogo y la primera cadena antes de conseguirlo.</p>
</section>

<section class="tres">
  <a class="tarjeta" href="/leer-gratis/"><h3>¿Todavía no te decidís?</h3><p>Leé gratis el prólogo y la Cadena I →</p></a>
  <a class="tarjeta" href="/videos/"><h3>Videos</h3><p>Filosofía, política y economía en YouTube y TikTok →</p></a>
  <a class="tarjeta" href="/sobre-el-autor/"><h3>El autor</h3><p>Quién es Facundo Batista y por qué escribió este libro →</p></a>
</section>

<section class="producto-mini">
  <img src="/img/libro-5.jpg" alt="Ejemplares del libro Libertad" width="1024" height="1024" loading="lazy">
  <div>
    <h2>Libertad — Facundo Batista</h2>
    <p>Ensayo filosófico · Tapa blanda · 174 páginas · 21 × 15 cm</p>
    {buy_box}
  </div>
</section>

<section class="caja ancho-video">
  <h2>Últimos videos</h2>
  {YT_EMBED}
  <p><a href="/videos/">Ver más videos →</a></p>
</section>

<section class="caja centro">
  <h2>Seguime en redes</h2>
  {social_links()}
</section>
"""
page("/", "Libertad, de Facundo Batista | Sitio oficial del libro",
     "Conocé Libertad, el ensayo filosófico de Facundo Batista. Leé gratis el prólogo y la primera cadena, consultá sus temas y conseguí el libro.",
     home, ld({"@type": "WebSite", "name": "Libertad — Facundo Batista", "url": DOMAIN + "/"}, BOOK, PERSON), active="/")

# ---------- LIBRO ----------
desc = (ROOT / "_content" / "descripcion.html").read_text(encoding="utf-8")
gal = "".join(f'<img src="/img/libro-{i}.jpg" alt="Libertad, de Facundo Batista — foto {i}" width="1024" height="1024" loading="{"eager" if i==1 else "lazy"}">' for i in range(1, 6))
libro = f"""
<section class="ficha">
  <div class="galeria">{gal}</div>
  <div class="ficha-txt">
    <h1>Libertad — Facundo Batista</h1>
    <p class="sub">Ensayo filosófico · Primera edición, noviembre de 2026</p>
    {buy_box}
  </div>
</section>
<article class="texto">{desc}</article>
<section class="caja centro">{buy_box}</section>
"""
page("/productos/libro-libertad/", "Libertad, de Facundo Batista | Ensayo de filosofía política",
     "¿Qué significa ser libre? Un ensayo que pone a prueba nuestras respuestas sobre la libertad: deseo, dinero, hambre, pertenencia y poder. Envíos a todo el país.",
     libro, ld(BOOK, PERSON), active="/productos/libro-libertad/")

# ---------- LEER GRATIS ----------
lg = (ROOT / "_content" / "leer-gratis.html").read_text(encoding="utf-8")
lector = f"""
<article class="texto lectura">
<h1>Leé gratis el comienzo de Libertad</h1>
{lg}
<hr>
<h3>¿Querés seguir leyendo?</h3>
<p>Esto fue solo la primera cadena. Quedan seis más: las causas, los grados de libertad, el poder, la necesidad, las instituciones y elegir las cadenas.</p>
{buy_box}
</article>
"""
page("/leer-gratis/", "Leé gratis el prólogo y la Cadena I de Libertad | Facundo Batista",
     "Leé gratis el prólogo y la primera cadena de Libertad, el ensayo de Facundo Batista sobre qué significa ser libre.",
     lector, ld({"@type": "WebPage", "name": "Leé gratis el comienzo de Libertad", "about": {"@id": BOOK["@id"]}}, BOOK, PERSON),
     active="/leer-gratis/")

# ---------- SOBRE EL AUTOR ----------
autor = f"""
<article class="texto">
<h1>Sobre el autor</h1>
<p><strong>Facundo Batista</strong> es de San Justo, La Matanza, provincia de Buenos Aires. Es emprendedor y estudia el Grado en Filosofía, Política y Economía en la UNIR.</p>
<p><em>Libertad</em> es su primer libro. Lo publicó en noviembre de 2026, a los 23 años. Lo escribió porque, en la Argentina de hoy, «libertad» es una palabra que se usa mucho y con mucha facilidad, y quería entender qué significa realmente: no solo cómo puede entenderse, sino qué conclusiones se pueden sacar de su estudio.</p>
<p>📖 <a href="/leer-gratis/">Leé gratis el prólogo y la Cadena I</a></p>
<p>👉 <a href="/productos/libro-libertad/">Conocé el libro Libertad</a></p>
<h2>Redes</h2>
{social_links()}
</article>
"""
page("/sobre-el-autor/", "Sobre el autor: Facundo Batista | Libertad",
     "Facundo Batista es de San Justo, Buenos Aires, emprendedor y estudiante de Filosofía, Política y Economía. Libertad es su primer libro.",
     autor, ld({"@type": "ProfilePage", "mainEntity": {"@id": PERSON["@id"]}}, PERSON, BOOK), active="/sobre-el-autor/")

# ---------- VIDEOS ----------
yt_list = "UU" + CFG["youtube_channel_id"][2:]
tt_user = CFG["tiktok_user"]
canal = next((s["url"] for s in CFG["socials"] if s["key"] == "youtube"), "#")
tt = next((s["url"] for s in CFG["socials"] if s["key"] == "tiktok"), "#")
YT_EMBED = f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/videoseries?list={yt_list}" title="Últimos videos de Facundo Batista en YouTube" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
TT_EMBED = f'<blockquote class="tiktok-embed" cite="https://www.tiktok.com/@{tt_user}" data-unique-id="{tt_user}" data-embed-type="creator" style="max-width:780px;min-width:288px;"><section><a target="_blank" href="https://www.tiktok.com/@{tt_user}">@{tt_user} en TikTok</a></section></blockquote><script async src="https://www.tiktok.com/embed.js"></script>'
videos = f"""
<article class="texto ancho">
<h1>Videos</h1>
<p>Videos sobre filosofía, política y economía: temas polémicos, experimentos mentales y las ideas de <em>Libertad</em>. Se actualizan solos con lo último que subo.</p>
<h2>YouTube</h2>
<p class="nota">Últimos videos del canal. Usá la lista de arriba a la derecha del reproductor para ver los anteriores.</p>
{YT_EMBED}
<div class="acciones"><a class="btn" href="{canal}" target="_blank" rel="noopener">Ver el canal de YouTube</a></div>
<h2 style="margin-top:48px">TikTok</h2>
{TT_EMBED}
<div class="acciones"><a class="btn btn-sec" href="{tt}" target="_blank" rel="noopener">Ver TikTok</a></div>
</article>
"""
page("/videos/", "Videos de Facundo Batista | Filosofía, política y economía",
     "Videos de Facundo Batista sobre filosofía, política y economía, y sobre las ideas de su libro Libertad.",
     videos, ld({"@type": "CollectionPage", "name": "Videos de Facundo Batista", "author": {"@id": PERSON["@id"]}}, PERSON), active="/videos/")

# ---------- CONTACTO ----------
contacto = f"""
<article class="texto">
<h1>Contacto</h1>
<p>Para consultas sobre el libro, envíos internacionales, presentaciones o entrevistas, escribime a:</p>
<p class="mail"><a href="mailto:{CFG['email']}">{CFG['email']}</a></p>
<p><a class="btn" href="mailto:{CFG['email']}?subject=Consulta%20sobre%20Libertad">Escribir un mail</a></p>
<h2>Redes</h2>
{social_links()}
</article>
"""
page("/contacto/", "Contacto | Libertad, de Facundo Batista",
     "Contacto de Facundo Batista, autor de Libertad: consultas sobre el libro, envíos, presentaciones y entrevistas.",
     contacto, active="/contacto/")

# ---------- COMPRAR ----------
mp = CFG.get("mercadopago_link", "")
pagar = (f'<a class="btn btn-mp" href="{esc(mp)}" target="_blank" rel="noopener">Pagar {PRICE} con Mercado Pago</a>'
         if mp else '<p class="aviso">El botón de pago se está configurando. Mientras tanto, escribinos y te pasamos el link de pago.</p>')
mailto = ("mailto:" + CFG["email"] + "?subject=Compr%C3%A9%20Libertad%20-%20datos%20de%20env%C3%ADo&body="
          "Nombre%20y%20apellido%3A%0ADNI%3A%0ADirecci%C3%B3n%20(calle%2C%20n%C3%BAmero%2C%20piso%2Fdepto)%3A%0ALocalidad%20y%20provincia%3A%0AC%C3%B3digo%20postal%3A%0ATel%C3%A9fono%3A%0A%C2%BFDedicatoria%3F%3A%0A")
comprar = f"""
<article class="texto">
<h1>Comprar Libertad</h1>
<div class="pasos">
  <div class="paso"><span>1</span><div><h3>Pagá con Mercado Pago</h3><p>Podés pagar con tarjeta, débito o dinero en cuenta. </p>{pagar}</div></div>
  <div class="paso"><span>2</span><div><h3>Mandanos tus datos de envío</h3><p>{esc(CFG["envio_label"])}</p><a class="btn btn-sec" href="{mailto}">Enviar mis datos por mail</a></div></div>
  <div class="paso"><span>3</span><div><h3>Recibí tu ejemplar</h3><p>Te confirmamos por mail cuando sale el envío.</p></div></div>
</div>
<p class="nota">¿Dudas o envío internacional? Escribí a <a href="mailto:{CFG['email']}">{CFG['email']}</a>.</p>
</article>
"""
page("/comprar/", "Comprar Libertad, de Facundo Batista",
     "Comprá Libertad, el ensayo de Facundo Batista: pagá con Mercado Pago y recibilo en tu casa.", comprar)

# ---------- 404 ----------
page("/404.html", "Página no encontrada | Facundo Batista", "Esta página no existe.",
     '<article class="texto centro"><h1>Esta página no existe</h1><p><a class="btn" href="/">Volver al inicio</a></p></article>')

# ---------- estáticos ----------
shutil.copy(ROOT / "estilos.css", OUT / "estilos.css")
shutil.copytree(ROOT / "img", OUT / "img", dirs_exist_ok=True)
urls = ["/", "/productos/libro-libertad/", "/leer-gratis/", "/sobre-el-autor/", "/videos/", "/contacto/", "/comprar/"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
print("ok", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")))
