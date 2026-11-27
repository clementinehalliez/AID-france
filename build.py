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
(root/'data/index.json').write_text(json.dumps(pages,ensure_ascii=False))
# Fiches synthétiques transcrites des PNG ; référentiels conservés séparément.
for key,body in re.findall(r'^# (\w+)\n(.*?)(?=^# \w+\n|\Z)',(root/'data/fiches.md').read_text(),re.M|re.S):
    p=next(p for p in pages if p['id']==key)
    chunks=re.split(r'^## (.+)$',body,flags=re.M)
    p['quick']=[dict(id=f'{key}-fiche-{i}',title=chunks[j],html=md(chunks[j+1]),text=chunks[j+1]) for i,j in enumerate(range(1,len(chunks),2))]
(root/'data/index.json').write_text(json.dumps(pages,ensure_ascii=False))
