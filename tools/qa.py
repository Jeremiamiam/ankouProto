import json,re,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/web/index.html?qa');pg.wait_for_function('window.QA&&window.QA.ready',timeout=30000)
    r=pg.evaluate('QA.run()');b.close()
if errs:print('ERREURS',errs)
json.dump(r,open('qa_report.json','w'))
cats=[('flèche','flèche→'),('bras','bras'),('sol','sous sol'),('genou','genou'),('saccade','saccade')]
print(f"{'scénario':14s}"+''.join(f"{c:>18s}" for c,_ in cats))
for sc,ch in r.items():
    row=f"{sc:14s}"
    for c,key in cats:
        vs=[(k,v) for k,v in ch.items() if key in k]
        if not vs: row+=f"{'ok':>18s}";continue
        k,v=max(vs,key=lambda kv:kv[1]['max']);u='' if c=='saccade' else 'cm';val=v['max'] if c=='saccade' else v['max']*100
        row+=f"{val:>9.1f}{u:2s}@{v['at']:<5}"
    print(row)
