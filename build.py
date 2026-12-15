import json, html, os, shutil, zipfile
S = json.load(open('data/site.json', encoding='utf-8'))
C = json.load(open('data/catalog.json', encoding='utf-8'))['personajes']
OUT = 'dist'
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + '/css')
e = html.escape

CSS = """
*{box-sizing:border-box}
:root{--bg:#f5f0e9;--ink:#292923;--muted:#736c61;--green:#27382f;--line:#d9d0c3;--card:#fff;--link:#365747}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}
a{color:var(--link)}
a:focus-visible,button:focus-visible{outline:3px solid var(--green);outline-offset:3px}
header.top{position:sticky;top:0;background:#f5f0e9f5;padding:16px 5%;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;z-index:2;border-bottom:1px solid var(--line)}
.brand{color:var(--ink);text-decoration:none;font-weight:700;letter-spacing:.02em}
.brand small{font-weight:400}
header nav{display:flex;gap:16px;align-items:center}
header nav a{color:var(--ink);text-decoration:none}
button,.btn{font:inherit;border:1px solid #837c70;border-radius:30px;background:transparent;padding:9px 16px;color:inherit;cursor:pointer;text-decoration:none;display:inline-block}
button:hover,button.active,.btn:hover{background:var(--ink);color:#fff}
main{max-width:1200px;margin:auto;padding:0 5% 40px}
.hero{background:var(--green);color:#f5f0e9;border-radius:16px;margin-top:24px;padding:clamp(24px,5vw,64px);display:grid;grid-template-columns:1.4fr 1fr;align-items:center;gap:20px}
.hero h1{font:clamp(34px,5.5vw,64px)/1.05 Georgia,serif;margin:0 0 12px}
.hero p{margin:0 0 18px;max-width:46ch}
.hero .btn{background:#f5f0e9;color:var(--green);border-color:#f5f0e9}
h2{font:30px Georgia,serif;margin:36px 0 12px}
h3{margin:0 0 6px}
.rail{display:flex;overflow-x:auto;gap:16px;padding-bottom:14px;scroll-snap-type:x mandatory}
.tile{min-width:220px;width:24%;flex-shrink:0;scroll-snap-align:start;border-radius:12px;background:var(--card);overflow:hidden;color:var(--ink);text-decoration:none;display:block}
.tile:hover{outline:2px solid #8a674e}
.tile svg{width:100%;display:block}
.tile span{display:block;padding:12px}
.tile small{display:block;color:var(--muted);margin-top:4px}
.actions{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}
.muted{color:var(--muted);font-size:15px}
.wrap{max-width:760px}
.look{border-top:1px solid var(--line);padding:14px 0}
.look p{margin:.3em 0}
.label{font-size:14px;color:var(--muted);font-weight:700}
.hack{background:#ebe3d6;border-radius:12px;padding:16px 18px}
.hack ol{margin:.4em 0 0;padding-left:1.3em}
.empty{border:1px dashed #b9afa0;border-radius:10px;padding:14px 16px;color:var(--muted)}
.note{border-left:4px solid #8a674e;padding:4px 14px;color:var(--muted)}
.pending{background:#fff3c4;color:#4a3b00;padding:0 4px;border-radius:3px}
.shop{list-style:none;padding:0;margin:0 0 8px}.shop li{background:var(--card);border-radius:10px;padding:12px 16px;margin:0 0 10px}
.pg{display:grid;grid-template-columns:200px 1fr;gap:24px;align-items:center;margin:28px 0 8px}
footer{border-top:1px solid var(--line);padding:22px 5%;color:var(--muted);font-size:15px}
footer ul{display:flex;gap:16px;list-style:none;padding:0;flex-wrap:wrap}
@media(max-width:600px){.hero,.shop{list-style:none;padding:0;margin:0 0 8px}.shop li{background:var(--card);border-radius:10px;padding:12px 16px;margin:0 0 10px}
.pg{grid-template-columns:1fr}.hero svg{max-height:210px}.tile{min-width:165px}}
"""
open(OUT + '/css/style.css', 'w', encoding='utf-8').write(CSS)

def art(c):
    col = e(c['color'])
    return (f'<svg viewBox="0 0 240 290" role="img" aria-label="Ilustración esquemática de una combinación de ropa" xmlns="http://www.w3.org/2000/svg">'
     f'<rect width="240" height="290" fill="{col}"/><circle cx="120" cy="135" r="100" fill="#fff" opacity=".13"/>'
     '<path d="M86 46 L52 64 30 157 57 164 72 105 70 178 170 178 168 105 183 164 210 157 188 64 154 46 120 79Z" fill="#f2e7d4" stroke="#40392f" stroke-width="2"/>'
     '<path d="M86 46 L120 79 103 124 76 65 M154 46 L120 79 137 124 164 65 M120 79V178" fill="none" stroke="#40392f" stroke-width="2"/>'
     '<path d="M78 187 H162 L170 270 H132 L120 214 108 270 H70Z" fill="#292d32"/>'
     '<circle cx="128" cy="139" r="3" fill="#40392f"/><circle cx="128" cy="157" r="3" fill="#40392f"/></svg>')

def analytics():
    t = S['analytics_token']
    if not t:
        return '<!-- Cloudflare Web Analytics: pega aqui el snippet (data/site.json, analytics_token) -->'
    return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{e(t)}"}}\'></script>'

def page(fname, title, desc, body, search=None, script=''):
    full = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search or desc)}">
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="top"><a class="brand" href="index.html">OTRA MANERA <small>/ de vestir</small></a><nav><a href="pide-una-prenda.html">Pide una prenda</a><button id="favbtn" type="button">Mis favoritos</button></nav></header>
{body}
<footer>
<p><strong>Aviso de afiliación.</strong> Algunos enlaces de esta web son de afiliado: si compras a través de ellos, podemos recibir una comisión sin coste extra para ti.</p>
<p>Proyecto editorial independiente, sin relación con las series, cadenas o marcas citadas. No usamos fotografías de las series: las ilustraciones son propias. Los looks son reinterpretaciones, no identificaciones exactas salvo indicación expresa.</p>
<ul><li><a href="aviso-legal.html">Aviso legal</a></li><li><a href="privacidad.html">Privacidad</a></li><li><a href="cookies.html">Cookies</a></li></ul>
</footer>
<dialog id="favdlg" style="border:0;border-radius:14px;background:#f5f0e9;color:#292923;max-width:640px;width:94%;padding:22px"></dialog>
<script>
var CH={json.dumps([{"s":c["slug"],"n":c["nombre"],"t":c["serie"]} for c in C],ensure_ascii=False)};
function getFav(){{try{{return JSON.parse(localStorage.getItem('fav')||'[]')}}catch(x){{return []}}}}
function setFav(a){{try{{localStorage.setItem('fav',JSON.stringify(a))}}catch(x){{}}}}
document.getElementById('favbtn').onclick=function(){{
 var f=getFav(),d=document.getElementById('favdlg');
 var l=CH.filter(function(c){{return f.indexOf(c.s)>-1}}).map(function(c){{return '<li><a href="'+c.s+'.html">'+c.n+'</a> <span class="muted">'+c.t+'</span></li>'}}).join('');
 d.innerHTML='<button type="button" id="favx" style="float:right">Cerrar</button><h2 style="margin-top:0">Mis favoritos</h2>'+(l?'<ul>'+l+'</ul>':'<p>Todavía no has guardado ninguno.</p>');
 document.getElementById('favx').onclick=function(){{d.close()}};
 if(d.showModal)d.showModal();
}};
{script}
</script>
{analytics()}
</body>
</html>'''
    open(f'{OUT}/{fname}', 'w', encoding='utf-8').write(full)

def tile(c):
    return f'<a class="tile" href="{c["slug"]}.html" data-tags="{e(" ".join(c["tags"]))}{" HackFacil" if c["hack_facil"] else ""}">{art(c)}<span><strong>{e(c["nombre"])}</strong><small>{e(c["serie"])}</small></span></a>'

buscados = [c for c in C if c['grupo'] == 'buscados']
pruebas = [c for c in C if c['grupo'] == 'pruebas']
filtros = [('Todos', ''), ('Sastrería', 'Sastrería'), ('Color', 'Color'), ('Cotidiano', 'Cotidiano'), ('Hack fácil', 'HackFacil')]
fb = ''.join(f'<button type="button" data-f="{e(v)}" class="{"active" if v=="" else ""}">{e(k)}</button>' for k, v in filtros)
form = (f'<p><a class="btn" rel="noopener" href="{e(S["formulario_url"])}">Abrir el formulario</a></p>' if S['formulario_url']
        else '<p class="empty"><span class="pending">PENDIENTE</span> Enlazar el formulario (formulario_url en data/site.json).</p>')

body = f'''<main>
<div class="hero"><div><small>ESTILO DE PANTALLA · A TU MANERA</small><h1>La inspiración no tiene talla.</h1><p>Descubre estilos que te gustan. Recréalos, adáptalos o transforma lo que ya tienes.</p><a class="btn" href="vicky.html">Explorar el estilo de Vicky</a></div><div>{art(C[0])}</div></div>
<h2>Los más buscados</h2>
<p class="muted">Ilustraciones originales de prendas, no fotografías de los personajes.</p>
<div class="rail">{"".join(tile(c) for c in buscados)}</div>
<h2>¿Qué te apetece hoy?</h2>
<div class="actions" id="filters">{fb}</div>
<div class="rail" id="styles">{"".join(tile(c) for c in C)}</div>
<h2>En pruebas</h2>
<p class="muted">Personajes que estamos probando. Dinos cuáles quieres ver desarrollados.</p>
<div class="rail">{"".join(tile(c) for c in pruebas)}</div>
<h2>¿Qué echas en falta?</h2>
<p>Pide una prenda concreta o un personaje nuevo.</p>
{form}
</main>'''
script = '''
var bs=document.querySelectorAll('#filters button');
bs.forEach(function(b){b.onclick=function(){
 bs.forEach(function(x){x.classList.remove('active')});b.classList.add('active');
 var f=b.getAttribute('data-f');
 document.querySelectorAll('#styles .tile').forEach(function(t){t.style.display=(!f||(' '+t.getAttribute('data-tags')+' ').indexOf(' '+f+' ')>-1)?'':'none'});
}});'''
page('index.html', S['nombre'], 'Estilo de personajes de series para mujeres de 45 a 65: qué buscar en cada prenda, cómo adaptarla a tu cuerpo y cómo transformar tu armario.', body,
     'Portada de una web de moda con un banner verde oscuro y filas deslizables de personajes de series, al estilo de una plataforma de streaming. Se puede filtrar por sastrería, color, cotidiano y hack fácil, y abrir una página por personaje con prendas, ajuste y un hack de armario.', script)

for c in C:
    piezas = ''.join(f'<div class="look"><h3>{e(p["tipo"])}</h3><p><span class="label">Qué buscar.</span> {e(p["buscar"])}</p><p><span class="label">A tu manera.</span> {e(p["ajuste"])}</p></div>' for p in c['piezas'])
    h = c['hack']
    pasos = ''.join(f'<li>{e(x)}</li>' for x in h['pasos'])
    if c['items']:
        items = '<ul class="shop">' + ''.join(f'<li><a rel="nofollow noopener" target="_blank" href="{e(i["url"])}"><strong>{e(i["titulo"])}</strong></a><br><span class="muted">{e(i["comercio"])}{(" · " + e(i["precio"])) if i["precio"] else ""}. {e(i["nota"])}</span></li>' for i in c['items']) + '</ul><p class="muted">Enlaces comprobados el 15/12/2026, sin aviso de agotado. Precio y stock pueden cambiar.</p>'
    else:
        items = '<p class="empty">Todavía no hemos verificado prendas para este personaje. Puedes <a href="pide-una-prenda.html">pedir una prenda</a>.</p>'
    fuentes = ('<h2>Fuentes</h2><ul>' + ''.join(f'<li><a rel="noopener" href="{e(f["url"])}">{e(f["titulo"])}</a></li>' for f in c['fuentes']) + '</ul>') if c['fuentes'] else ''
    nota = f'<p class="note">{e(c["nota_fuente"])}</p>' if c['nota_fuente'] else ''
    body = f'''<main><div class="wrap">
<div class="pg"><div>{art(c)}</div><div><p class="muted">{e(c["serie"])}</p><h1 style="font:38px Georgia,serif;margin:0 0 8px">{e(c["nombre"])}</h1><p>{e(c["gancho"])}</p><button type="button" id="favtog"></button></div></div>
<h2>Dónde conseguirlo</h2>{items}
<h2>Su estilo</h2><p>{e(c["estilo"])}</p>{nota}
<h2>Prendas clave</h2>{piezas}
<h2>Hackea el look</h2>
<div class="hack"><h3>{e(h["titulo"])}</h3><p class="muted">Dificultad: {e(h["dificultad"])}. Reversible: {e(h["reversible"])}.</p><ol>{pasos}</ol></div>
{fuentes}
<p style="margin-top:28px"><a class="btn" href="index.html">Volver a la portada</a></p>
</div></main>'''
    sc = f'''
var SL="{c["slug"]}",tb=document.getElementById('favtog');
function ref(){{tb.textContent=getFav().indexOf(SL)>-1?'Quitar de favoritos':'Guardar favorito'}}
tb.onclick=function(){{var f=getFav(),i=f.indexOf(SL);if(i>-1)f.splice(i,1);else f.push(SL);setFav(f);ref()}};ref();'''
    page(f'{c["slug"]}.html', f'{c["nombre"]}, {c["serie"]}', f'Estilo de {c["nombre"]} ({c["serie"]}): prendas clave, cómo adaptarlas a tu cuerpo y un hack de armario.', body, None, sc)

page('pide-una-prenda.html', 'Pide una prenda', 'Dinos qué prenda o personaje quieres encontrar.', f'''<main><div class="wrap"><h1 style="font:38px Georgia,serif">Pide una prenda</h1>
<p>Dinos de qué serie, qué personaje y qué prenda. También puedes proponer un personaje nuevo. Lo que más se pida lo trabajamos primero.</p>{form}</div></main>''')
P = lambda t: f'<span class="pending">{e(t)}</span>'
def legal(f, t, txt):
    page(f, t, t, f'<main><div class="wrap"><h1 style="font:38px Georgia,serif">{t}</h1><p class="note">Borrador pendiente de revisión por la titular antes de publicar.</p>{txt}</div></main>')
legal('aviso-legal.html', 'Aviso legal', f'<p>Titular: {P(S["titular"])}. NIF: {P(S["nif"])}. Domicilio: {P(S["domicilio"])}. Contacto: {P(S["email"])}.</p><p>Contenido editorial sobre moda inspirada en series. Contiene enlaces de afiliación: si compras a través de ellos, el titular puede percibir una comisión. Las marcas y series citadas pertenecen a sus propietarios y se nombran solo a efectos informativos.</p><p>Última actualización: {e(S["fecha"])}.</p>')
legal('privacidad.html', 'Política de privacidad', f'<p>Responsable: {P(S["titular"])}, contacto {P(S["email"])}.</p><p>Esta web no pide registro. Si usas el formulario de peticiones, los datos que envíes se usan solo para responderte y decidir qué contenidos preparar.</p><p>Medimos visitas con Cloudflare Web Analytics, sin cookies y sin identificar a las personas. Los favoritos se guardan solo en tu navegador. Los comercios a los que enlazamos aplican sus propias políticas.</p><p>Puedes ejercer tus derechos de acceso, rectificación y supresión escribiendo al contacto indicado.</p>')
legal('cookies.html', 'Política de cookies', '<p>Esta web no instala cookies propias ni de analítica.</p><p>Al hacer clic en un enlace de afiliación, el comercio o la red de afiliación (por ejemplo Awin o Amazon) puede instalar una cookie para atribuir la compra. La gestiona el comercio y su duración depende del programa.</p>')
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n')
with zipfile.ZipFile('otra-manera-de-vestir-web.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for r, _, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(r, f); z.write(p, os.path.relpath(p, OUT))
print(sorted(os.listdir(OUT)))
