import csv,math,re,sys
rd=lambda f:list(csv.reader(open(f,encoding='utf-8',newline='')))
rw=rd('docs/CARTAS-Kanto-rework.csv')[1:]
tp=rd('docs/CARTAS-Kanto-tipos-PS.csv')[1:]
dn=rd('docs/DANO-Kanto.csv')[1:]
ata={r[0]:r for r in rd('docs/ATAQUES-Kanto.csv')[1:]}
tpd={(r[0],r[1]):r for r in tp}
dd={}
for r in dn: dd.setdefault((r[0],r[1]),{})[r[2]]=r
GOL={'Doble Ataque':2,'Doble Golpe':2,'Doble Patada':2,'Huesomerang':2,'Ataque Furia':3,'Bombardeo':3,'Doblebofetón':3,'Carámbano':3,'Puño Cometa':3}
AREA={'Hoja Afilada','Burbuja','Onda Ígnea','Ácido','Ciclón','Rapidez','Brillo Mágico','Hipervoz','Explosión','Autodestrucción'}
def rnd10(x): return int(math.floor(x/10+0.5))*10
def cost(p): return 1 if p<=45 else 2 if p<=75 else 3 if p<=95 else 4 if p<=125 else 5
lo,hi=int(sys.argv[1]),int(sys.argv[2]); ex=sys.argv[3]=='ex' if len(sys.argv)>3 else False
for r in rw:
    n,name=r[0],r[1]
    if name.endswith(' ex')!=ex or not lo<=int(n)<=hi: continue
    t=tpd[(n,name)]; off=int(t[3])
    for a,c,dm,tx in ((r[9],r[10],r[11],r[12]),(r[13],r[14],r[15],r[16])):
        if not a: continue
        A=ata.get(a)
        pot=A[5] if A else None
        if not(pot and pot.isdigit()):
            if dm: print(f'#{n} {name} {a}: SIN POTENCIA en ATAQUES ({A[5] if A else "no existe"}) daño {dm} coste {c}')
            continue
        g=GOL.get(a,1); p=int(pot)
        raw=1.1*math.sqrt(off*p*g)
        if a in AREA: raw*=0.75
        calc=rnd10(raw)
        dmn=re.sub(r'[+×x]','',dm) or '0'
        ct=cost(p*g)
        flag=[]
        if str(calc)!=dmn: flag.append(f'daño repo {dm} vs calc {calc} (off {off} pot {p} g {g})')
        if int(c)!=ct: flag.append(f'coste repo {c} vs tabla {ct}')
        if flag: print(f'#{n} {name} {a}: '+'; '.join(flag)+' | '+tx[:70])
