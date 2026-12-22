import re,json,sys,xml.dom.minidom as md
A='assets/'; O='out/'
tones=json.load(open(O+'tones.json')); an=json.load(open(O+'anchors.json'))
def grp(f,i):
    t=open(A+f).read(); md.parseString(t)
    return re.search(rf'<g id="{i}">.*?</g>\s*(?=</svg>)',t,re.S).group(0)
def cell(head,tone,layers_back='',layers_front='',vb='0 0 512 512',beard=None,w=300,h=300):
    s=open(f'{O}heads/head-{head}.svg').read().replace(' width="512" height="512"','').replace('viewBox="0 0 512 512"',f'viewBox="{vb}"')
    s=re.sub(r'(<svg[^>]*>)',lambda m:m.group(1)+layers_back,s,count=1)
    b=''
    if beard:
        hh=an['heads'][head]; sx=hh['halfWidthAt']['280']/82; sy=(hh['chinY']-270)/82
        b=f'<g transform="translate(256 270) scale({sx:.4f} {sy:.4f}) translate(-256 -270)">{beard}</g>'
    s=s.replace('</svg>',b+layers_front+'</svg>')
    t=tones[tone]
    st=f'--skin:{t["skin"]};--skin-shade:{t["shade"]};--skin-line:{t["line"]};--lip:{t["lip"]};--brow:#33211a;--iris:#5a3d2b;--shirt:#5b6b8c;--hair:#4a3222;--hair-shade:#33211a'
    return f'<div style="{st};width:{w}px;height:{h}px;background:#fff;overflow:hidden">{s}</div>'
heads=['oval','round','square','narrow']
f01=grp('hair-front-01.svg','hair-front'); f06=grp('hair-front-06.svg','hair-front'); b06=grp('hair-back-06.svg','hair-back')
b02=grp('beard-02.svg','beard'); m01=grp('mustache-01.svg','mustache')
rows=[]
rows.append(''.join(cell(h,2,layers_front=f01) for h in heads))
rows.append(''.join(cell(h,4,layers_back=b06,layers_front=f06) for h in heads))
rows.append(''.join(cell(h,1,layers_front=m01,beard=b02,vb='116 190 280 240',h=257) for h in heads))
rows.append(''.join(cell(h,5,layers_back=b06,layers_front=f06+m01,beard=b02) for h in heads[:2]+heads[3:]) )
html='<meta charset=utf-8><body style="margin:8px;background:#eee"><div style="display:grid;grid-template-columns:repeat(4,300px);gap:6px">'+''.join(rows)+'</div>'
open('/tmp/fit/final.html','w').write(html)
