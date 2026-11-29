import re,json, pathlib,mistune
root=pathlib.Path(__file__).parent
md=mistune.create_markdown(escape=True,plugins=['table','url'])
raw=(root/'data/REFERENTIEL_AID_FRANCE.md').read_text()
parts=re.split(r'^## Partie \d+ — .*$',raw,flags=re.M)[1:]
keys=['comparatif','op5','780g','ciq','camaps']; names=['Comparatif','Omnipod 5 · SmartAdjust','MiniMed 780G · SmartGuard','Tandem · Control-IQ','YpsoPump · CamAPS FX']
assert len(parts)==5
pages=[]
for key,name,body in zip(keys+['optimisation','veille'],names+['Optimisation clinique','Veille et mises à jour'],parts+[(root/'data/05_OPTIMISATION_CLINIQUE.md').read_text(),(root/'data/06_VEILLE_ET_MISES_A_JOUR.md').read_text()]):
    chunks=re.split(r'^(#{2,3}) (.+)$',body,flags=re.M); sections=[]
    for i,(title,content) in enumerate([('Périmètre et version',chunks[0])]+[(chunks[j+1],chunks[j+2]) for j in range(1,len(chunks),3)]):
        sections.append(dict(id=f'{key}-{i}',title=title,html=md(content),text=content))
    pages.append(dict(id=key,name=name,sections=sections))
for key,name,filename in [('grossesse','Grossesse et AID','07_GROSSESSE_ET_AID.md'),('bolus','Bolus et corrections','08_BOLUS_ET_CORRECTIONS.md')]:
    body=(root/'data'/filename).read_text()
    chunks=re.split(r'^## (.+)$',body,flags=re.M)
    pages.append(dict(id=key,name=name,sections=[dict(id=f'{key}-{i}',title=t,html=md(c),text=c) for i,(t,c) in enumerate([('Périmètre et validation',chunks[0])]+list(zip(chunks[1::2],chunks[2::2])))]))
pages.append(dict(id='liberty',name='CamAPS FX · Liberty',sections=[]))
# Fiches synthétiques transcrites des PNG ; référentiels conservés séparément.
for key,body in re.findall(r'^# (\w+)\n(.*?)(?=^# \w+\n|\Z)',(root/'data/fiches.md').read_text(),re.M|re.S):
    p=next(p for p in pages if p['id']==key)
    chunks=re.split(r'^## (.+)$',body,flags=re.M)
    p['quick']=[dict(id=f'{key}-fiche-{i}',title=chunks[j],html=md(chunks[j+1]),text=chunks[j+1]) for i,j in enumerate(range(1,len(chunks),2))]
# Public presentation metadata; original text remains indexed.
for p in pages:
    if p['id'] not in keys+['liberty']: continue
    for s in p['sections']:
        title=s['title']
        s['group']='sources' if re.search(r'\bsources\b',title,re.I) else 'internal' if re.search(r'^Périmètre et version$|Historique des modifications|Statut de validation',title,re.I) else 'technical'
        s['displayTitle']=re.sub(r'^\d+(?:\.\d+)*\.\s*','',title)
        if s['group']=='sources':
            clean=re.sub(r'`[^`]+\.(?:pdf|pptx|md)`', '',s['text'],flags=re.I)
            s['displayHtml']=md(clean)
cam=next(p for p in pages if p['id']=='camaps')
lib=next(p for p in pages if p['id']=='liberty')
start=next(i for i,s in enumerate(cam['sections']) if 'CamAPS Liberty — complément technique' in s['title'])
lib['sections']=cam['sections'][start+1:]
cam['sections']=cam['sections'][:start]
# Preserve original section IDs for existing favorites and deep links.
for s in lib['sections']:
    s['group']='sources' if s['title']=='Sources et statut' else 'technical'
# The Liberty bibliography references C1; include the corresponding source explicitly.
base=next(s for s in cam['sections'] if s['group']=='sources')
line=next(l for l in base['text'].splitlines() if l.startswith('- C1 :'))
ls=next(s for s in lib['sections'] if s['group']=='sources')
ls['displayHtml']=md(re.sub(r'`[^`]+\.(?:pdf|pptx|md)`','',line+'\n'+ls['text'],flags=re.I))
(root/'data/index.json').write_text(json.dumps(pages,ensure_ascii=False))
