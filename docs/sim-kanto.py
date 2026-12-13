import csv,json,re,random,math,collections,sys
import os;R=os.path.dirname(os.path.abspath(__file__))+'/'
rd=lambda f:list(csv.DictReader(open(R+f,encoding='utf-8-sig')))
core={}
for l in open(R+'CORE-Kanto.html',encoding='utf-8').read().splitlines():
    if re.match(r'^\[\d+,"',l):
        s=l.rstrip(';,')
        while True:
            try:r=json.loads(s);break
            except: s=s[:-1]
        core[r[0]]=r
AT={a['Ataque']:a for a in rd('ATAQUES-Kanto.csv')}
HP={int(x['Nº']):x for x in rd('CARTAS-Kanto-tipos-PS.csv') if x['Nº'].isdigit()}
C={}
for d in rd('DANO-Kanto.csv'):
    n=int(d['Nº']); h=HP[n]
    if n not in C:
        C[n]=dict(n=n,name=d['Carta'],hp=int(h['PS']),type=h['Tipo'],weak=h['Debilidad'],res=h['Resistencia'],ret=core[n][5] if n in core else 1,stage=core[n][2] if n in core else 1,off=int(d['Ofensiva']),m=[])
    a=AT[d['Ataque']]
    C[n]['m'].append((d['Ataque'],int(float(a['Coste'])),int(d['Daño'])))
HEADS=lambda:random.random()<.5
class P:
    def __init__(s,c): s.c=c; s.hp=c['hp']; s.reset()
    def reset(s):
        s.cond=None;s.ct=0;s.poison=s.burn=s.seed=s.night=False
        s.out=0;s.inc=0;s.blind=0;s.trap=0;s.ring=False;s.charge=False;s.roll=0;s.last=None;s.prot=False
class S:
    def __init__(s,team): s.b=[P(C[n]) for n in team];s.a=0;s.e=10;s.screen=0;s.hz=[False,False]
    @property
    def p(s): return s.b[s.a]
def calc(g,me,op,name,base):
    a,d=me.p,op.p
    if not base: return 0
    x=base
    if name=='Bola Voltio': x=round(1.2*math.sqrt(a.c['off']*(40+20*max(0,d.c['ret']-a.c['ret'])))/10)*10
    if name=='Desenrollar': x=base*2**(min(a.roll,2))
    if name=='Cargatóxica' and d.poison or name=='Infortunio' and (d.cond or d.poison or d.burn) or name=='Salmuera' and d.hp<=d.c['hp']/2: x*=2
    x+=a.out+d.inc
    if g['rain']: x+=20 if a.c['type']=='Agua' else -20 if a.c['type']=='Fuego' else 0
    if a.burn: x-=10
    if op.screen: x-=20
    if d.c['weak']==a.c['type']: x*=2
    if d.c['res']==a.c['type']: x-=30
    return max(0,x)
SC={'Gruñido':-10,'Danza Pluma':-20,'Onda Anómala':-20}
UP={'Desarrollo':(10,0),'Danza Espada':(20,0),'Fortaleza':(0,10),'Refugio':(0,10),'Rizo Defensa':(0,10),'Barrera':(0,20),'Danza Aleteo':(10,10),'Rompecoraza':(20,-10)}
SLEEP={'Bostezo':True,'Canto':True,'Hipnosis':True,'Somnífero':True,'Espora':False}
PAR={'Deslumbrar','Onda Trueno','Paralizador'};CONF={'Rayo Confuso','Supersónico'}
PSN={'Polvo Veneno','Lodo Tóxico'};HIT_PSN={'Bomba Lodo','Puya Nociva','Picotazo Veneno','Polución'}
BLIND={'Ataque Arena','Kinético','Pantallahumo'};CURE={'Absorber','Megaagotar','Gigadrenado','Chupavidas','Puño Drenaje'}
TRAP={'Constricción','Repetición','Giro Fuego','Bucle Arena'}
def value(g,me,op,m):
    n,c,base=m;a,d=me.p,op.p
    dmg=calc(g,me,op,n,base)
    threat=max([calc(g,op,me,*(x[0],x[2])) for x in d.c['m']]+[40])
    free=not(d.cond or d.poison or d.burn)
    if base:
        v=min(dmg,d.hp)+(80 if dmg>=d.hp else 0)
        if n in ('Explosión','Autodestrucción'): v-=a.hp*.8
        if n=='Patada Salto Alta': v=v*.5-25
        if n in('Infierno','Puño Dinámico'): v*=.5
        if n in CURE: v+=min(dmg/2,a.c['hp']-a.hp)*.6
        if n=='Sumisión': v-=15
        if n=='Rayo Solar' and not a.charge: v*=.6
        return v
    if n in SC: return 0 if d.out<=-40 else min(-SC[n],40+d.out)*4
    if n=='Látigo': return 0 if d.inc>=20 else 45
    if n in UP:
        o,df=UP[n]; return 0 if a.out>=40 or a.inc<=-40 else (o+df)*4
    if n in SLEEP: return threat*(.5 if SLEEP[n] else 1) if free else 0
    if n in PAR: return threat*.8 if free else 0
    if n in CONF: return threat*.3 if free else 0
    if n in PSN: return 60 if free else 0
    if n=='Pesadilla': return 60 if d.cond=='sleep' and not d.night else 0
    if n=='Drenadoras': return 0 if d.seed else 50
    if n in BLIND: return 0 if d.blind else threat*.6
    if n in ('Cara Susto','Disparo Demora'): return 25*min(2,op.e)
    if n=='Rencor': return 25*min(1,op.e)
    if n in('Agilidad','Pulimento'): return 30*min(2,10-me.e)
    if n in('Amortiguador','Luz Lunar'): return min(100,a.c['hp']-a.hp)*.9
    if n=='Acua Aro': return 0 if a.ring else 45
    if n in('Protección','Vasta Guardia'): return 0 if a.last==n else threat*.6
    if n=='Pantalla Luz': return 0 if me.screen else 50
    if n=='Danza Lluvia': return 30 if not g['rain'] and a.c['type']=='Agua' else 0
    if n in('Púas Tóxicas','Trampa Rocas'): return 0 if op.hz[n=='Trampa Rocas'] else 45
    if n in('Remolino','Rugido'): return 25 if d.out>0 or d.inc<0 else 0
    return 0
def best(g,me,op,e):
    lam=0 if e>=9 else 22
    b=None;bv=0
    for m in me.p.c['m']:
        if m[1]<=e:
            v=value(g,me,op,m)-lam*m[1]
            if v>bv: b,bv=m,v
    return b,bv
def enter(me,i):
    me.p.reset();me.a=i;p=me.p
    if me.hz[0]: p.poison=True
    if me.hz[1]: p.hp-=30
def pick(g,me,op):
    alive=[i for i,p in enumerate(me.b) if p.hp>0]
    def sc(i):
        o=me.a;me.a=i
        v=max([calc(g,me,op,x[0],x[2]) for x in me.p.c['m']])-.6*max(calc(g,op,me,x[0],x[2]) for x in op.p.c['m'])+me.p.hp*.3
        me.a=o;return v
    return max(alive,key=sc),sc
def deaths(g,T):
    for k in (0,1):
        me=T[k]
        while me.p.hp<=0:
            if not any(p.hp>0 for p in me.b): return 1-k
            enter(me,pick(g,me,T[1-k])[0])
    return None
def check(g,T,first):
    for k in (first,1-first):
        me=T[k];p=me.p
        if p.poison:p.hp-=10
        if p.burn:
            p.hp-=20
            if HEADS():p.burn=False
        if p.night and p.cond=='sleep':p.hp-=20
        if p.seed: p.hp-=10; o=T[1-k].p; o.hp=min(o.c['hp'],o.hp+10) if o.hp>0 else o.hp
        if p.ring and p.hp>0:p.hp=min(p.c['hp'],p.hp+20)
        if p.cond=='sleep' and HEADS():p.cond=None;p.night=False
def use(g,T,k,m,U):
    me,op=T[k],T[1-k];a,d=me.p,op.p;n,c,base=m
    me.e-=c;U[(a.c['name'],n)]+=1
    if n=='Rayo Solar':
        if not a.charge: a.charge=True; return
        a.charge=False
    if a.blind:
        if not HEADS(): a.last=n;a.roll=0;return
    if a.cond=='conf' and not HEADS(): a.last=n;return
    a.roll=a.roll+1 if n=='Desenrollar' and a.last==n else 0
    blocked=d.prot
    if base:
        if n=='Patada Salto Alta' and not HEADS(): a.hp-=50;a.last=n;return
        if n in('Infierno','Puño Dinámico') and not HEADS(): a.last=n;return
        x=0 if blocked else calc(g,me,op,n,base)
        dealt=min(x,d.hp);d.hp-=x
        if n in('Explosión','Autodestrucción'):a.hp=0
        if n=='Sumisión':a.hp-=30
        if n in CURE:a.hp=min(a.c['hp'],a.hp+int(dealt/20)*10)
        if n=='Machada':me.e=max(0,me.e-1)
        if not blocked:
            if n=='Tumba Rocas':op.e=max(0,op.e-1)
            if n=='Bofetón Lodo':d.blind=max(d.blind,1)
            if n in TRAP:d.trap=1
            if n=='Chispa' and HEADS():d.cond='par';d.ct=2
            if n in HIT_PSN and HEADS():d.poison=True
            if n=='Infierno':d.burn=True
            if n=='Puño Dinámico' and d.cond!='par':d.cond='conf';d.ct=1
    elif n in UP:
        o,df=UP[n];a.out=min(40,a.out+o);a.inc=max(-40,a.inc-df)
    elif n in('Agilidad','Pulimento'):me.e=min(10,me.e+2)
    elif n in('Amortiguador','Luz Lunar'):a.hp=min(a.c['hp'],a.hp+100)
    elif n=='Acua Aro':a.ring=True
    elif n in('Protección','Vasta Guardia'):a.prot=True
    elif n=='Pantalla Luz':me.screen=3
    elif n=='Danza Lluvia':g['rain']=6
    elif n in('Púas Tóxicas','Trampa Rocas'):op.hz[n=='Trampa Rocas']=True
    elif not blocked:
        if n in SC:d.out=max(-40,d.out+SC[n])
        if n=='Látigo':d.inc=min(40,d.inc+10)
        if n in SLEEP and (not SLEEP[n] or HEADS()):d.cond='sleep'
        if n=='Pesadilla' and d.cond=='sleep':d.night=True
        if n in PAR and HEADS():d.cond='par';d.ct=2
        if n in CONF and HEADS():d.cond='conf';d.ct=1
        if n in PSN:d.poison=True
        if n=='Drenadoras':d.seed=True
        if n in BLIND:d.blind=2
        if n in('Cara Susto','Disparo Demora'):op.e=max(0,op.e-2)
        if n=='Rencor':op.e=max(0,op.e-1)
        if n in('Remolino','Rugido'):
            al=[i for i,p in enumerate(op.b) if p.hp>0 and i!=op.a]
            if al: enter(op,pick(g,op,me)[0] if pick(g,op,me)[0]!=op.a else al[0])
    a.last=n
def turn(g,T,k,U):
    me,op=T[k],T[1-k];a=me.p
    op.p.prot=False
    can=a.cond not in('sleep','par')
    m,v=best(g,me,op,me.e) if can else (None,0)
    others=[i for i,p in enumerate(me.b) if p.hp>0 and i!=me.a]
    switched=False
    if others and a.cond not in('sleep','par') and not a.trap and me.e>=a.c['ret'] and not a.charge:
        i,sc=pick(g,me,op)
        cur=max(calc(g,me,op,x[0],x[2]) for x in a.c['m'])
        if i!=me.a and sc(i)-sc(me.a)>90 and (cur<70 or calc(g,op,me,op.p.c['m'][-1][0],op.p.c['m'][-1][2])>=a.hp):
            if not any(x[0]=='Teletransporte' for x in a.c['m']): me.e-=a.c['ret']
            enter(me,i);switched=True
    if not switched:
        if m: use(g,T,k,m,U)
        else: me.e=min(10,me.e+1); a.last=None;a.roll=0
    p=me.p
    if not switched:
        if p.blind:p.blind-=1
        if p.cond in('par','conf'):
            p.ct-=1
            if p.ct<=0:p.cond=None
        p.trap=0
    if me.screen:me.screen-=1
    if g['rain']:g['rain']-=1
    me.e=min(10,me.e+1)
def game(t0,t1,U):
    g={'rain':0};T=[S(t0),S(t1)];k=0
    for t in range(300):
        turn(g,T,k,U)
        w=deaths(g,T)
        if w is None: check(g,T,k);w=deaths(g,T)
        if w is not None:return w,t+1
        k=1-k
    return None,300
def run(pool,N,seed=1):
    random.seed(seed);W=collections.Counter();G=collections.Counter();U=collections.Counter();turns=[];first=draw=0
    for i in range(N):
        t=random.sample(pool,12);t0,t1=t[:6],t[6:]
        w,n=game(t0,t1,U);turns.append(n)
        if w is None:draw+=1;continue
        first+=w==0
        for k,tm in enumerate((t0,t1)):
            for c in tm:G[c]+=1;W[c]+=w==k
    return {c:W[c]/G[c] for c in pool},U,sum(turns)/N,first/(N-draw),draw/N
for st in (1,2,3):
    pool=[n for n,c in C.items() if c['stage']==st]
    r,U,t,f,dr=run(pool,3000)
    print('\nFASE',st,len(pool),'cartas; turnos',round(t),'gana 1º',round(f,2),'sin final',round(dr,3))
    o=sorted(r,key=r.get,reverse=True)
    fm=lambda n:f"{C[n]['name']} {r[n]*100:.0f}% (PS {C[n]['hp']}, of {C[n]['off']}, {C[n]['type']}: {', '.join(m[0]+' '+str(m[1]) for m in C[n]['m'])})"
    for n in o[:8]:print(' +',fm(n))
    for n in o[-8:]:print(' -',fm(n))
    x=[C[n]['hp']+C[n]['off'] for n in o];y=[r[n] for n in o];mx=sum(x)/len(x);my=sum(y)/len(y)
    cov=sum((a-mx)*(b-my) for a,b in zip(x,y));vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y)
    print(' corr PS+of',round(cov/(vx*vy)**.5,2),' sd winrate',round((vy/len(y))**.5,3))
    used=collections.Counter()
    for (c,n),v in U.items():used[n]+=v
    print(' nunca usados:',sorted({m[0] for n in pool for m in C[n]['m']}-set(used)))
