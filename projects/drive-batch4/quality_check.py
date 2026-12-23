import os,re,sys
root=os.path.dirname(os.path.abspath(__file__))
bad=[]
for slug in sorted(os.listdir(root)):
    p=os.path.join(root,slug)
    if not os.path.isdir(p): continue
    for f in ("index.html","source.html","README.md"):
        if not os.path.isfile(os.path.join(p,f)): bad.append(f"{slug}/{f} missing")
    h=open(os.path.join(p,"index.html"),encoding="utf-8").read()
    if "<title>" not in h or 'name="description"' not in h: bad.append(slug+" head")
print("FAIL",bad) if bad else print("PASS 10 projects")
sys.exit(1 if bad else 0)
