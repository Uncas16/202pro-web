"""Genera index.html a partir de plantilla.html y datos.json.
Uso:  python3 _fuente/construir.py
Para agregar o quitar shows, talentos o videos, edita datos.json y vuelve a ejecutar."""
import json, html, pathlib, datetime
from collections import OrderedDict

AQUI = pathlib.Path(__file__).parent
d = json.loads((AQUI / 'datos.json').read_text(encoding='utf-8'))
e = lambda s: html.escape(s or '', quote=True)
MESES = {'ENE':'Enero','FEB':'Febrero','MAR':'Marzo','ABR':'Abril','MAY':'Mayo','JUN':'Junio','JUL':'Julio','AGO':'Agosto','SEP':'Septiembre','OCT':'Octubre','NOV':'Noviembre','DIC':'Diciembre'}
PIN = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/></svg>'

shows = []
for s in d['shows']:
    lugar = ' · '.join(x for x in [s['lugar'], s['ciudad']] if x)
    shows.append(f'''      <li class="evento" data-mes="{e(s['mes'])}" data-tipo="{e(s['tipo'])}">
        <div class="evento__fecha"><b>{e(s['dia'])}</b><span>{e(s['mes'])}</span></div>
        <img class="evento__afiche" src="{e(s['img'])}" alt="" loading="lazy" width="76" height="76">
        <div>
          <h3>{e(s['titulo'])}</h3>
          <span class="evento__tipo">{e(s['tipo'])}</span>
          <p class="evento__lugar">{PIN}{e(lugar)}</p>
        </div>
        <a class="boton" href="{e(s['tickets'])}" target="_blank" rel="noopener">Comprar tickets</a>
      </li>''')

meses = list(OrderedDict.fromkeys(s['mes'] for s in d['shows']))
tipos = list(OrderedDict.fromkeys(s['tipo'] for s in d['shows']))
f_mes = '\n        '.join(f'<button class="filtro" data-mes="{e(m)}" aria-pressed="false">{e(MESES.get(m, m))}</button>' for m in meses)
f_tipo = '\n        '.join(f'<button class="filtro" data-tipo="{e(t)}" aria-pressed="false">{e(t)}</button>' for t in tipos)

VISIBLES = 12
talentos = '\n'.join(f'''      <li class="talento"{' hidden' if i >= VISIBLES else ''}>
        <img src="{e(t['img'])}" alt="{e(t['nombre'])}" loading="lazy" width="520" height="693">
        <div><h3>{e(t['nombre'])}</h3><span>{e(t['pais'])}</span></div>
      </li>''' for i, t in enumerate(d['talentos']))

videos = '\n'.join(f'''      <li>
        <div class="video__marco" style="background-image:url('https://img.youtube.com/vi/{e(v['id'])}/hqdefault.jpg')">
          <button data-id="{e(v['id'])}" aria-label="Reproducir video de {e(v['titulo'])}"><span><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg></span></button>
        </div>
        <span class="etiqueta">{e(v['tipo'])}</span>
        <h3>{e(v['titulo'])}</h3>
        <p>{e(v['detalle'])}</p>
      </li>''' for v in d['videos'])

reemplazos = {
    '{{SHOWS}}': '\n'.join(shows), '{{FILTROS_MES}}': f_mes, '{{FILTROS_TIPO}}': f_tipo,
    '{{TALENTOS}}': talentos, '{{VIDEOS}}': videos,
    '{{N_SHOWS}}': str(len(d['shows'])), '{{N_PAISES}}': str(len({s['pais'] for s in d['shows']})),
    '{{N_TALENTOS}}': str(len(d['talentos'])), '{{ANIO}}': '2027',
    '{{ANIO_ACTUAL}}': str(datetime.date.today().year),
}
out = (AQUI / 'plantilla.html').read_text(encoding='utf-8')
for k, v in reemplazos.items():
    out = out.replace(k, v)
assert '{{' not in out, 'Quedó un marcador sin reemplazar'
(AQUI.parent / 'index.html').write_text(out, encoding='utf-8')
print('index.html generado:', len(d['shows']), 'shows,', len(d['talentos']), 'talentos')
