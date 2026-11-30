import re,json,pathlib,mistune
r=pathlib.Path(__file__).parent
md=mistune.create_markdown(escape=True,plugins=['table','url'])
pages=json.loads((r/'data/index.json').read_text()); by={p['id']:p for p in pages}
def split(s,level):
 c=re.split(r'^'+('#'*level)+r' (.+)$',s,flags=re.M);return dict(zip(c[1::2],c[2::2]))
def entry(id,title,text,source):return dict(id=id,title=title,text=text,html=md(text),source=source)
b=split((r/'editorial/Bolus_et_modes.md').read_text(),1);g=split((r/'editorial/Grossesse.md').read_text(),2);individual=split(g['Fiches individuelles'],3)
keys={'op5':'Omnipod 5','780g':'MiniMed 780G','ciq':'Control-IQ 7.7','camaps':'CamAPS FX hybride','liberty':'CamAPS Liberty'}
for k,n in keys.items():
 p=by[k]; parts=split(b[n],2); old=p['quick']; bol=parts['Bolus et corrections']; modes=next((v for t,v in parts.items() if t.startswith('Modes spécifiques')),None)
 if k=='liberty':modes='| État | Fonctionnement |\n|---|---|\n| Auto ON, Liberty ON | Boucle complète ; bolus repas facultatifs |\n| Auto ON, Liberty OFF | Hybride ; bolus repas habituels |\n| Auto OFF | Insulinothérapie conventionnelle |\n\nBoost et Ease-off : voir les réserves de la fiche bolus.'
 modes=re.sub(r'^Schéma à deux colonnes :.*?Anticiper','Anticiper',modes,flags=re.M)
 gt=individual[{'ciq':'Control-IQ','liberty':'Liberty'}.get(k,n)]+'\n\n[Objectifs et recommandations communes](#grossesse)'
 for i,s in enumerate(old):
  if s['id']==k+'-bolus':old[i]=entry(s['id'],'Bolus et corrections',bol,'08_BOLUS_ET_CORRECTIONS.md')
  if s['id']==k+'-grossesse':old[i]=entry(s['id'],'Grossesse et post-partum',gt,'07_GROSSESSE_ET_AID.md')
 old.insert(next(i for i,s in enumerate(old) if s['id']==k+'-bolus'),entry(k+'-modes','Modes spécifiques',modes,'REFERENTIEL_AID_FRANCE.md'))
by['grossesse']['sections']=[by['grossesse']['sections'][0]]+[entry('grossesse-ed-'+str(i),t,v,'07_GROSSESSE_ET_AID.md') for i,(t,v) in enumerate(g.items()) if t!='Fiches individuelles']+ [s for s in by['grossesse']['sections'] if 'Sources et traçabilité' in s['title'] or 'Validation restante' in s['title']]
by['bolus']['sections'].insert(0,entry('bolus-reperes','Repères cliniques',b['Repères transversaux'],'08_BOLUS_ET_CORRECTIONS.md'))
(r/'data/index.json').write_text(json.dumps(pages,ensure_ascii=False))
