from corner import *
def simplify(o,a,orders,maxd=50000):
    d=np.arange(8,maxd+1)
    b=np.rint(d[:,None]*a).astype(np.int32)
    take=(b[:,0]>0)&(b[:,6]<d)&(np.diff(b)>0).all(1)
    d=d[take];b=b[take]
    rel=[o]+[k for k in orders if k!=o]
    for h in range(0,len(d),5000):
        bit=slice(h,h+5000)
        res=batch(b[bit]/d[bit,None],rel)
        sel=np.nonzero(res[:,0]-res[:,1:].max(1)>1e-12)[0]
        for z in sel[:8]:
            m=h+z
            ords,v=full(b[m]/d[m])
            if ords[0,0]==o and v[0,0]-v[0,1]>1e-12:
                return (int(d[m]),tuple(map(int,b[m])),str(ords[0,1]),float(v[0,0]-v[0,1]))
if __name__=='__main__':
 o=sys.argv[1]
 a=np.array([float(x) for x in sys.argv[2:]])
 orders=list(dict.fromkeys(known+family()))
 for i in range(3):
    b,_=tune(o,a,orders,1000+i,150)
    print(o,i,*b,full(b)[0][0])
    print(simplify(o,b,orders))
