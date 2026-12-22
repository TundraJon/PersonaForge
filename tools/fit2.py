import re,json,xml.dom.minidom as md
A='assets/'; O='out/'
tones=json.load(open(O+'tones.json')); an=json.load(open(O+'anchors.json'))
def grp(f,i):
    t=open(A+f).read(); md.parseString(t)
    return re.search(rf'<g id="{i}">.*?</g>\s*(?=</svg>)',t,re.S).group(0)
def cell(head,tone,hair,shade,back='',front='',beard=None,vb='0 0 512 512',w=300,h=300):
    s=open(f'{O}heads/head-{head}.svg').read().replace(' width="512" height="512"','').replace('viewBox="0 0 512 512"',f'viewBox="{vb}"')
    s=re.sub(r'(<svg[^>]*>)',lambda m:m.group(1)+back,s,count=1)
    b=''
    if beard:
        hh=an['heads'][head]; sx=hh['halfWidthAt']['280']/82; sy=(hh['chinY']-270)/82
        b=f'<g transform="translate(256 270) scale({sx:.4f} {sy:.4f}) translate(-256 -270)">{beard}</g>'
    s=s.replace('</svg>',b+front+'</svg>')
    t=tones[tone]
    st=f'--skin:{t["skin"]};--skin-shade:{t["shade"]};--skin-line:{t["line"]};--lip:{t["lip"]};--brow:{shade};--iris:#5a3d2b;--shirt:#5b6b8c;--hair:{hair};--hair-shade:{shade}'
    return f'<div style="{st};width:{w}px;height:{h}px;background:#fff;overflow:hidden">{s}</div>'
heads=['oval','round','square','narrow']
COL={'brown':('#4a3222','#33211a'),'blond':('#e0b84f','#b98f2e'),'black':('#1f1a1a','#0e0b0b'),'red':('#b5451f','#8a3115'),'white':('#e6e6e6','#b9b9b9')}
g=lambda n,l='hair-front':grp(n,l)
rows=[]
W=240
bk=g('hair-back-03.svg','hair-back'); fr=g('hair-front-03.svg'); b03=g('beard-03.svg','beard'); m02=g('mustache-02.svg','mustache')
for col,tone in (('brown',2),('blond',1),('black',4)):
    rows.append(''.join(cell(h,tone,*COL[col],back=bk,front=fr,w=W,h=W) for h in heads))
rows.append(''.join(cell(h,3,*COL['brown'],back=bk,front=fr+m02,beard=b03,w=W,h=W) for h in heads))
html=f'<meta charset=utf-8><body style="margin:8px;background:#eee"><div style="display:grid;grid-template-columns:repeat(4,{W}px);gap:6px">'+''.join(rows)+'</div>'
open('/tmp/fit/new4.html','w').write(html)
