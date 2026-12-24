import json, sys, threading
import topics
from concurrent.futures import ThreadPoolExecutor
N="""Henry Fuseli|Joseph Wright of Derby|Edvard Munch|Artemisia Gentileschi|Rembrandt|Francisco de Zurbarán|Georges de La Tour|Matthias Grünewald|Albrecht Dürer|Hans Holbein the Younger|Lucas Cranach the Elder|Hans Baldung|Gustave Moreau|Odilon Redon|Caspar David Friedrich|John Martin|Paul Delaroche|Alexandre Cabanel|William-Adolphe Bouguereau|John William Waterhouse|Vasily Vereshchagin|Nikolai Ge|Peter Paul Rubens|Salvator Rosa|James Ensor|Félicien Rops|Jean-Paul Laurens|Gerard van Honthorst|Valentin de Boulogne|Pieter Bruegel the Elder|Jacques-Louis David|El Greco|Titian|Mattia Preti|Luca Giordano|Hugo Simberg|Akseli Gallen-Kallela|Ivan Kramskoi|Vasily Perov|Vasily Surikov|Evelyn De Morgan|John Everett Millais|Guido Reni|Orazio Gentileschi|Diego Velázquez|J. M. W. Turner|Jan Matejko|Elihu Vedder|George Frederic Watts|Jacob Jordaens|Tintoretto|Andrea Mantegna""".split("|")
b,_=topics.load()
have={t["wikipedia"].lower() for t in b["topics"]}|{r["wikipedia"].lower() for r in b.get("rejected",[])}
old=list(topics.MASTER_LISTS)
old=set(topics.MASTER_LISTS.values())
part=int(sys.argv[1])
import re,time,sources
for n in (N+sorted(old-set(N)))[part::4]:
    t0=time.time()
    d=sources.api("en.wikipedia.org",action="query",list="categorymembers",cmtitle=f"Category:Paintings by {n}",cmnamespace=0,cmlimit="max")
    L=[m["title"] for m in ((d or {}).get("query",{}).get("categorymembers",[]))]
    L=[t for t in L if t.lower() not in have and not topics.SKIP_LINK.match(t)]
    ok=[]
    for i in range(0,len(L),50):
        q=sources.api("en.wikipedia.org",action="query",titles="|".join(L[i:i+50]),prop="info|pageimages",piprop="original",pilimit="max")
        if q is None: ok.append("API-NONE")
        for p in ((q or {}).get("query",{}).get("pages",{}) or {}).values():
            if p.get("length",0)>=6000 and (p.get("original") or {}).get("width",0)>=topics.MIN_WIDTH: ok.append(p["title"])
    print(f"RES {len(ok):3d} of {len(L):3d} new | {n} | api {'ok' if d else 'NONE'} {time.time()-t0:.0f}s :: "+"; ".join(ok),flush=True)
    time.sleep(1)
