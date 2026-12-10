import sys,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read().split('\f')
for i,p in enumerate(t,1):
    L=[re.sub(r'\s{2,}',' | ',l.strip()) for l in p.splitlines() if l.strip()]
    if not L: 
        if i<len(t): print(f"p{i}: [no text]")
        continue
    caps=[l for l in L if len(l)<60 and sum(c.isupper() for c in l)>=5 and sum(c.isupper() for c in l)>0.6*sum(c.isalpha() for c in l)]
    nums=[l for l in L if re.fullmatch(r'\D{0,25}\b\d{1,3}\b\D{0,25}',l) and len(l)<40]
    sc=" [SCN]" if re.search(r"(?i)battle ?zone|victory conditions|\bforces\b",p) else ""
    print(f"p{i}{sc}: "+" // ".join(L[:2])[:110]+("  H: "+" / ".join(caps[:4])[:160] if caps else "")+("  #"+nums[-1][:30] if nums else ""))
