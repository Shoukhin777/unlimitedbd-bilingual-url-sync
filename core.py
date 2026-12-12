# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=2**64-1):
    if isinstance(x,str) and re.fullmatch(r"[0-9]{1,20}",x):x=int(x)
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
from urllib.parse import urlsplit,unquote
def path(s):
    s=text(s,500);p=urlsplit(s);decoded=unquote(s)
    if not s.startswith("/") or s.startswith("//") or p.scheme or p.netloc or p.query or p.fragment or "\\" in decoded or any(ord(c)<=32 for c in decoded) or any(x in (".","..") for x in decoded.split("/")) or decoded.startswith("//"):raise ValueError("relative content path required")
    return s
def run(d):
    prev={};oldpaths={}
    for x in rows(d["previous"],1000):
        i=ident(x["id"])
        if i in prev:raise ValueError("duplicate baseline")
        prev[i]={k:path(x[k]) for k in ("bn","en")}
        for v in prev[i].values():
            if v in oldpaths:raise ValueError("duplicate baseline path")
            oldpaths[v]=i
    cur={};owners={};issues=[]
    for x in rows(d["pages"],2000):
        i=ident(x["id"]);l=x["language"];v=path(x["path"])
        if l not in ("bn","en"):raise ValueError("language")
        if l in cur.setdefault(i,{}):issues.append({"id":i,"reason":"duplicate_language"})
        cur[i][l]=v
        if v in owners:issues.append({"id":i,"reason":"duplicate_path"})
        owners[v]=i
    if issues:return {"mappings":[],"redirects":[],"issues":issues,"safe":False}
    maps=[];redirects=[]
    for i in sorted(set(prev)|set(cur)):
        p=cur.get(i,{})
        if set(p)!={"bn","en"}:issues.append({"id":i,"reason":"incomplete_pair"});continue
        maps.append(dict(p,id=i))
        for l in ("bn","en"):
            a=prev.get(i,{}).get(l);b=p[l]
            if a and a!=b:
                if a in owners:issues.append({"id":i,"reason":"old_path_still_active"})
                else:redirects.append({"from":a,"to":b})
    return {"mappings":maps,"redirects":redirects,"issues":issues,"safe":not issues}
