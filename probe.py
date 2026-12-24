import sys, time, topics
b,_=topics.load()
have={t["wikipedia"].lower() for t in b["topics"]}|{r["wikipedia"].lower() for r in b.get("rejected",[])}
t0=time.time()
out=topics.list_candidates(10,set(have),len(b["topics"])+int(sys.argv[1]))
for o in out: print("RES",o["person"],"|",o["wikipedia"],"|",o["why"])
print("RES total",len(out),f"{time.time()-t0:.0f}s")
