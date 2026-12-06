import pathlib, time, json
from playwright.sync_api import sync_playwright
A = pathlib.Path(__file__).resolve().parent.parent
JS = """()=>{const s=document.querySelectorAll('.slide')[cur]; const st=document.getElementById('stage').getBoundingClientRect();
const out={fuera:[],chico:[]};
s.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width==0||r.height==0)return; const cs=getComputedStyle(e);
 if(cs.visibility=='hidden'||cs.display=='none')return;
 if(r.right>st.right+2||r.bottom>st.bottom+2||r.left<st.left-2||r.top<st.top-2) out.fuera.push(e.tagName+'.'+e.className+' '+(e.textContent||'').slice(0,30));
 const own=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());
 const sc=st.width/1920; const px=parseFloat(cs.fontSize);
 if(own&&px<32) out.chico.push(px+' '+e.tagName+' '+e.textContent.trim().slice(0,30));});
return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="msedge"); pg=b.new_page(viewport={"width":1920,"height":1080})
    pg.goto((A/"NexuZ_presentacion.html").as_uri()+"?pdf=1"); time.sleep(1)
    n=pg.evaluate("slides.length")
    for i in range(n):
        pg.evaluate(f"go({i})"); time.sleep(0.4)
        pg.screenshot(path=str(A/"capturas"/f"d{i+1:02d}.png"))
        r=pg.evaluate(JS)
        if r["fuera"] or r["chico"]: print(i+1,pg.evaluate("slides[cur].dataset.title||slides[cur].dataset.titulo"),json.dumps(r,ensure_ascii=False))
    print(n)
    b.close()
