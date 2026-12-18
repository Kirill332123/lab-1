"""Граф переходов. Номера на рёбрах расшифрованы в легенде."""
from html import escape
from math import hypot

def render(rows):
    palette=['#75ae09','#00a2ce','#fb5324','#ffb602','#143455']
    body=['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="1010" viewBox="0 0 1180 1010">',
          '<rect width="100%" height="100%" fill="white"/>',
          '<defs><marker id="arr" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#627683"/></marker></defs>']
    def text(x,y,label,size=19):
        body.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#152538">{escape(label)}</text>')
    def circle(x,y,r,color):
        body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
    def edge(p,q,k):
        x,y=p
        u,v=q
        dx,dy=u-x,v-y
        n=hypot(dx,dy)
        a,b=dx/n,dy/n
        body.append(f'<line x1="{x+25*a}" y1="{y+25*b}" x2="{u-26*a}" y2="{v-26*b}" stroke="#627683" stroke-width="2.4" marker-end="url(#arr)"/>')
        m,h=(x+u)/2,(y+v)/2
        circle(m,h,12,"white")
        text(m,h+6,str(k),17)
    seq=[r[0] for r in rows[1:5]]
    pos=dict(zip(seq,[(395,293),(395,627),(785,627),(785,293)]))
    pos.update(INIT=(75,293),STOP=(395,52))
    proc=(590,460)
    if rows[-1][0]!=seq[0]:
        pos['STOP']=(1100,850)
    # Предикат и вызовы относятся к синему узлу, а не к состоянию.
    layout=[((225,190),(110,70),[(315,65)]),
            ((235,460),(106,372),[(106,548)]),
            ((590,757),(405,851),[(705,851)]),
            ((945,460),(1060,372),[(1060,548),(949,620)]),
            ((590,167),(591,47),[(740,110),(890,185)]),
            ((230,293-193),(65,50),[])]
    if pos['STOP'][0]==395:
        pos['STOP']=(402,49)
        layout[0]=((220,185),(81,77),[(277,77)])
        layout[5]=((475,165),(580,76),[])
        layout[4]=((630,210),(796,76),[(935,125),(1042,220)])
    else:
        layout[0]=((220,185),(81,77),[(277,77)])
        layout[5]=((1020,767),(1080,668),[(895,835)])
        layout[4]=((590,163),(500,76),[(677,73),(405,138)])
    nodes=[]
    labels={'Разворот вверх':'Курс 90°','Разворот влево':'Курс 180°',
            'Разворот вниз':'Курс 270°','Разворот вправо':'Курс 0°',
            'Начало нового витка':'turn + 1'}
    for s in seq:
        edge(pos[s],proc,2)
    for i,(src,dst,cond,acts) in enumerate(rows):
        t,c,aps=layout[i]
        edge(pos[src],pos[dst],1)
        edge(pos[src],t,3)
        edge(t,pos[dst],4)
        edge(c,t,5)
        nodes.extend([(t,1,'T'+str(i+1)),(c,2,'?')])
        for j,act in enumerate(acts):
            edge(t,aps[j],6)
            nodes.append((aps[j],3,str(j+1)))
            text(aps[j][0],aps[j][1]+(-37 if aps[j][1]<100 else 48),labels[act])
        label=cond.replace(' >= ',' ≥ ').replace(' <= ',' ≤ ').replace(' == ',' = ').replace(' and ',' ∧ ').replace(' - ','−')
        cx,cy=c
        text(min(max(137,cx),1043),cy+(-37 if cy<500 or cy==668 else 48),label,18)
    for (x,y),k,name in nodes:
        circle(x,y,24,palette[k])
        text(x,y+7,name,20)
    for name,(x,y) in pos.items():
        circle(x,y,25,palette[0])
        text(x,y+5,name,14 if len(name)>4 else 16)
    circle(*proc,28,palette[4])
    body.append('<text x="590" y="467" text-anchor="middle" font-family="sans-serif" font-size="21" fill="white">10</text>')
    for i,label in enumerate(['1  Переходить в','2  Выполнять в','3  Исходное состояние → переход',
                              '4  Переход → новое состояние','5  Быть условием перехода','6  Вызывать действие']):
        text([193,582,971][i%3],945+i//3*38,label,19)
    return ''.join(body)+'</svg>'
