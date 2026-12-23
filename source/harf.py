"""Small TrueType reader: turns text into SVG outlines, so the map needs no font."""
import struct
class Font:
    def __init__(s, path, tag):
        s.d=d=open(path,'rb').read(); s.tag=tag; s.used={}
        s.t={d[12+i*16:16+i*16].decode():struct.unpack('>II',d[20+i*16:28+i*16]) for i in range(struct.unpack('>H',d[4:6])[0])}
        u=lambda f,o:struct.unpack_from('>'+f,d,o)
        s.u=u; h=s.t['head'][0]; s.em=u('H',h+18)[0]; s.long=u('h',h+50)[0]
        s.nh=u('H',s.t['hhea'][0]+34)[0]
        c=s.t['cmap'][0]; s.map={}
        for i in range(u('H',c+2)[0]):
            p,e,o=u('HHI',c+4+i*8); o+=c
            if u('H',o)[0]==4 and p in (0,3):
                n=u('H',o+6)[0]//2; E=u(f'{n}H',o+14); S=u(f'{n}H',o+16+2*n); D=u(f'{n}h',o+16+4*n); ro=o+16+6*n; R=u(f'{n}H',ro)
                for k in range(n):
                    for ch in range(S[k],min(E[k],0xFFFE)+1):
                        g=(ch+D[k])&0xFFFF if R[k]==0 else u('H',ro+2*k+R[k]+2*(ch-S[k]))[0]
                        if R[k] and g: g=(g+D[k])&0xFFFF
                        if g: s.map[ch]=g
                break
    def adv(s,g): return s.u('H',s.t['hmtx'][0]+4*min(g,s.nh-1))[0]
    def cont(s,g):
        l=s.t['loca'][0]; a,b=s.u('II',l+4*g) if s.long else [2*v for v in s.u('HH',l+2*g)]
        if a==b: return []
        o=s.t['glyf'][0]+a; n=s.u('h',o)[0]; o+=10
        if n<0:
            out=[]
            while True:
                fl,gi=s.u('HH',o); o+=4
                if fl&1: x,y=s.u('hh',o); o+=4
                else: x,y=s.u('bb',o); o+=2
                m=[1,0,0,1]
                if fl&8: v=s.u('h',o)[0]/16384; m=[v,0,0,v]; o+=2
                elif fl&0x40: v=s.u('hh',o); m=[v[0]/16384,0,0,v[1]/16384]; o+=4
                elif fl&0x80: m=[v/16384 for v in s.u('4h',o)]; o+=8
                assert fl&2
                out+=[[(p*m[0]+q*m[2]+x,p*m[1]+q*m[3]+y,on) for p,q,on in c] for c in s.cont(gi)]
                if not fl&0x20: return out
        ends=s.u(f'{n}H',o); o+=2*n; o+=2+s.u('H',o)[0]; N=ends[-1]+1; F=[]
        while len(F)<N:
            f=s.d[o]; o+=1; F.append(f)
            if f&8: F+=[f]*s.d[o]; o+=1
        co=[]
        for sh,sm in ((2,16),(4,32)):
            v=0; r=[]
            for f in F:
                if f&sh: v+=s.d[o] if f&sm else -s.d[o]; o+=1
                elif not f&sm: v+=s.u('h',o)[0]; o+=2
                r.append(v)
            co.append(r)
        out=[]; a=0
        for e in ends: out.append([(co[0][i],co[1][i],F[i]&1) for i in range(a,e+1)]); a=e+1
        return out
    def path(s,g):
        o=''
        for c in s.cont(g):
            mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2,1)
            p=[]
            for i,q in enumerate(c):
                if not q[2] and not c[i-1][2]: p.append(mid(c[i-1],q))
                p.append(q)
            k=next(i for i,q in enumerate(p) if q[2]); p=p[k:]+p[:k]+[p[k]]
            xy=lambda q:f'{round(q[0])} {round(-q[1])}'
            o+='M'+xy(p[0]); i=1
            while i<len(p):
                if p[i][2]: o+='L'+xy(p[i]); i+=1
                else: o+='Q'+xy(p[i])+' '+xy(p[i+1]); i+=2
            o+='Z'
        return o
    def width(s,t,z): return sum(s.adv(s.map[ord(c)]) for c in t)*z/s.em
    def text(s,t,x,y,z,fill,anchor='l'):
        w=s.width(t,z); x-={'l':0,'m':w/2,'r':w}[anchor]; k=z/s.em; X=0
        o=f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.4f})">'
        for c in t:
            g=s.map[ord(c)]
            if c!=' ': s.used[g]=1; o+=f'<use href="#{s.tag}{g}" x="{X}"/>'
            X+=s.adv(g)
        return o+'</g>'
    def defs(s): return ''.join(f'<path id="{s.tag}{g}" d="{s.path(g)}"/>' for g in s.used)
