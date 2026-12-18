# Banc de test : lancer `python3 -m http.server 8765` à la racine du dépôt, puis `python3 tools/qa.py`
import json,re,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    import os
    ex='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    b=p.chromium.launch(executable_path=ex,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/web/index.html?qa');pg.wait_for_function('window.QA&&window.QA.ready',timeout=30000)
    r=pg.evaluate('QA.run()');b.close()
if errs:print('ERREURS',errs)
json.dump(r,open('qa_report.json','w'))
cats=[('flèche','flèche→'),('bras','bras'),('sol','sous sol'),('genou','envers'),('glisse','glisse'),('saccade','saccade'),('recule','recule'),('avance cam','avance cam'),('à-coup cam','à-coup cam'),('cadre','cadre')]
print(f"{'scénario':14s}"+''.join(f"{c:>18s}" for c,_ in cats))
for sc,ch in r.items():
    row=f"{sc:14s}"
    for c,key in cats:
        vs=[(k,v) for k,v in ch.items() if key in k]
        if not vs: row+=f"{'ok':>18s}";continue
        k,v=max(vs,key=lambda kv:kv[1]['max']);u={'saccade':'','recule':'m/s','avance cam':'m','à-coup cam':'','cadre':''}.get(c,'cm');val=v['max'] if c in('saccade','recule','avance cam','à-coup cam','cadre') else v['max']*100
        row+=f"{val:>9.1f}{u:2s}@{v['at']:<5}"
    print(row)
ic={sc:int(ch['contacts objet']['max']) if 'contacts objet' in ch else 0 for sc,ch in r.items() if sc.startswith('inter')}
if ic:print('interactions menées au bout :',', '.join(f'{k} {v}' for k,v in ic.items()))
