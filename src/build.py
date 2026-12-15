import base64,os,glob,json
s=open('src.html').read()
x=open('xu.b64').read().strip()
s=s.replace('%%XU%%','data:image/webp;base64,'+x)
u=lambda p:'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
for k in ['logo','mascot','homeBg','win','timeup','dead']:
  p=f'img/{k}.webp'; s=s.replace(f'%%A_{k}%%',u(p) if os.path.exists(p) else '')
b={}
for p in sorted(glob.glob('img/boss-*.webp')): b[int(p[-7:-5])]=u(p)
s=s.replace('%%A_boss%%',json.dumps(b))
def grp(pre):
  return {os.path.basename(p)[len(pre)+1:-5]:u(p) for p in sorted(glob.glob(f'img/{pre}-*.webp'))}
s=s.replace('%%A_ic%%',json.dumps(grp('ic'))).replace('%%A_face%%',json.dumps(grp('face'))).replace('%%A_hat%%',json.dumps(grp('hat')))
s=s.replace('%%A_tut%%',json.dumps({int(os.path.basename(p)[4]):u(p) for p in sorted(glob.glob('img/tut-*.webp'))}))
s=s.replace('%%A_body%%',u('img/body.webp') if os.path.exists('img/body.webp') else '')
open('index.html','w').write(s); print(os.path.getsize('index.html'))
