import time

GOAL="123456780"

class N:
    def init(s,x,p=None,a=None): s.x,s.p,s.a=x,p,a
    def path(s):
        r=[]
        while s.p: r.append(s.a); s=s.p
        return r[::-1]

def inv(x):
    a=[int(i) for i in x if i!='0']
    return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))

def ok(x): return inv(x)%2==0

def suc(n):
    x=n.x; z=x.index('0'); r,c=divmod(z,3); m=[]
    if r>0:m.append((-3,"U"))
    if r<2:m.append((3,"D"))
    if c>0:m.append((-1,"L"))
    if c<2:m.append((1,"R"))
    return [N(x[:z]+x[z+d]+x[z+1:nz]+x[z]+x[nz+1:],n,a)
            for d,a in m for nz in [z+d]]

def dfs(start):
    if not ok(start): return None
    st=[N(start)]; vis=set(); t=time.time(); c=0
    while st:
        n=st.pop(); c+=1
        if n.x==GOAL: return n.path(),c,time.time()-t
        vis.add(n.x)
        st+= [s for s in suc(n) if s.x not in vis]
    return None

if name=="main":
    r=dfs("867254301")
    if r:
        p,n,t=r
        print(p,len(p),n,f"{t:.4f}s")
    else: print("No solution")