# Aggiunge fonti indipendenti a voci o attestazioni tecniche già presenti, senza perdere la nota della verifica precedente.
# Uso: python3 tools/verifica/integra.py data/atlante.json <registro.json>
# Record: {"id","fonti":[[istituzione,titolo,url]],"nota","residuo"?,"correzioni"?,"togli"?}
#   residuo: assente = lascia il «Non verificato sulle fonti» com'è; "" = chiuso; testo = quello che resta da verificare.
import json, sys, runpy, re, unicodedata, collections
path, reg = sys.argv[1:3]
raw = open(path).read(); d = json.loads(raw); R = json.load(open(reg))
S = d['sources']; ids = {s['id'] for s in S}; per_url = {s['url'].rstrip('/').lower(): s for s in S if s.get('url')}
voci = {x['id']: x for x in d['entities'] + d['events']}; tec = {x['id']: x for x in d['technologies']}
SEP = ' Non verificato sulle fonti: '
def tipo(i):
    i = i.lower()
    if 'unesco world' in i: return 'world_heritage_record'
    if any(k in i for k in ('encyclop', 'treccani', 'mactutor', 'ebsco')): return 'encyclopedia'
    if any(k in i for k in ('museum', 'smarthistory', 'museo')): return 'museum_or_educational'
    if any(k in i for k in ('pnas', 'plos', 'science', 'arxiv', 'heliyon')): return 'academic_article'
    return 'institutional_document'
def slug(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:48].strip('-')
nuove = 0
for r in R:
    x = voci.get(r['id']) or tec[r['id']]
    g = '/'.join(reversed(r['data'].split('-')))
    agg = []
    for inst, tit, url in r['fonti']:
        s = per_url.get(url.rstrip('/').lower())
        if not s:
            base = sid = 'src-v-' + slug(inst.split('(')[0] + ' ' + tit); n = 2
            while sid in ids: sid = f'{base}-{n}'; n += 1
            s = dict(id=sid, institution=inst, title=tit, url=url, source_type=tipo(inst), supports=[], notes=f'Fonte aggiunta come riscontro indipendente il {g}.')
            S.append(s); ids.add(sid); per_url[url.rstrip('/').lower()] = s; nuove += 1
        agg.append(s['id'])
    x['source_ids'] = list(dict.fromkeys([s for s in x['source_ids'] if s not in (r.get('togli') or [])] + agg))
    x.update(r.get('correzioni') or {})
    if x['id'] in tec:
        vecchia = r.get('nota_base', x.get('notes') or '')
        x['notes'] = (vecchia + ' ' if vecchia else '') + f'Verificata il {g}: ' + r['nota']
        x['editorial_status'] = 'source-checked'
    else:
        testa, _, resto = (x.get('notes') or '').partition(SEP)
        resto = r.get('residuo', resto)
        x['notes'] = testa.strip() + f' Riscontro del {g}: ' + r['nota'] + (SEP + resto if resto else '')
    x['verified_on'] = r['data']
# fonti senza alcuna voce collegata: si tolgono dall'elenco; «supports» rifatto sulle voci e sulle attestazioni
sup = collections.defaultdict(list)
for x in d['entities'] + d['events'] + d['technologies']:
    for s in x['source_ids']: sup[s].append(x['id'])
tolte = [s['id'] for s in S if s['id'] not in sup]
d['sources'] = [s for s in S if s['id'] in sup]
for s in d['sources']: s['supports'] = sup[s['id']]
d['update_date'] = max(r['data'] for r in R)
nota = 'v0.80: attestazioni tecniche verificate e seconda fonte indipendente per le voci principali'
if nota not in d['editorial_notes']: d['editorial_notes'].append(nota)
json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
if raw.endswith('\n'): open(path, 'a').write('\n')
print('record', len(R), '· fonti nuove', nuove, '· fonti tolte', len(tolte), tolte)
