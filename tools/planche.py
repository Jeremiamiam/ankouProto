from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import io
names=['contact G','descente','passage','montée','contact D','descente','passage','montée']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':300,'height':420});errs=[];pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html?qa&couleurs');pg.wait_for_function('window.QA&&window.QA.ready',timeout=30000)
    pg.evaluate("document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.display='none')")
    rows=[]
    for mode in ['walk','run']:
        row=[]
        for k in range(8):
            pg.evaluate(f"SHEET('{mode}',{k})");pg.wait_for_timeout(60)
            im=Image.open(io.BytesIO(pg.screenshot(type='png')));d=ImageDraw.Draw(im);d.text((8,8),('MARCHE ' if mode=='walk' else 'COURSE ')+str(k)+' '+names[k],fill=(255,255,255));row.append(im)
        rows.append(row)
    print(errs);b.close()
W,H=rows[0][0].size;sheet=Image.new('RGB',(W*8,H*2))
for j,row in enumerate(rows):
    for i,im in enumerate(row):sheet.paste(im,(i*W,j*H))
sheet.save('planche_cycles.jpg',quality=85)
