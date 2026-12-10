import sys,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read().split('\f')
n=int(sys.argv[2]) if len(sys.argv)>2 else 5
for i,p in enumerate(t,1):
    L=[l.strip() for l in p.splitlines() if l.strip()]
    if not L and i==len(t): continue
    heads=[]
    for l in L:
        s=re.sub(r'\s{3,}',' | ',l)
        if len(s)<70 and (s.isupper() and len(re.sub('[^A-Z]','',s))>=4):
            heads.append(s)
    top=[re.sub(r'\s{3,}',' | ',l)[:110] for l in L[:n]]
    print(f"--- p{i} ({len(L)} lines)")
    for x in top: print("   ",x)
    h=[x for x in heads if x not in top][:8]
    if h: print("  H:", " / ".join(h)[:300])
