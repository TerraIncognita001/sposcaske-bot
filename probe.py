import json, sys, threading
import topics
from concurrent.futures import ThreadPoolExecutor
N="""Henry Fuseli|Joseph Wright of Derby|Edvard Munch|Artemisia Gentileschi|Rembrandt|Francisco de Zurbarán|Georges de La Tour|Matthias Grünewald|Albrecht Dürer|Hans Holbein the Younger|Lucas Cranach the Elder|Hans Baldung|Gustave Moreau|Odilon Redon|Caspar David Friedrich|John Martin|Paul Delaroche|Alexandre Cabanel|William-Adolphe Bouguereau|John William Waterhouse|Vasily Vereshchagin|Nikolai Ge|Peter Paul Rubens|Salvator Rosa|James Ensor|Félicien Rops|Jean-Paul Laurens|Gerard van Honthorst|Valentin de Boulogne|Pieter Bruegel the Elder|Jacques-Louis David|El Greco|Titian|Mattia Preti|Luca Giordano|Hugo Simberg|Akseli Gallen-Kallela|Ivan Kramskoi|Vasily Perov|Vasily Surikov|Evelyn De Morgan|John Everett Millais|Guido Reni|Orazio Gentileschi|Diego Velázquez|J. M. W. Turner|Jan Matejko|Elihu Vedder|George Frederic Watts|Jacob Jordaens|Tintoretto|Andrea Mantegna""".split("|")
b,_=topics.load()
have={t["wikipedia"].lower() for t in b["topics"]}|{r["wikipedia"].lower() for r in b.get("rejected",[])}
old=list(topics.MASTER_LISTS)
P={f"Category:Paintings by {n}":n for n in N}
P.update({k:topics.MASTER_LISTS[k] for k in old})
P.update({f"Category:Paintings by {topics.MASTER_LISTS[k]}":topics.MASTER_LISTS[k] for k in old})
for page,name in P.items():
    topics.MASTER_LISTS={page:name}
    got=topics.list_candidates(99,set(have),1,per_page=99)
    print(f"{len(got):3d}  {page} :: "+"; ".join(g["wikipedia"] for g in got[:12]),flush=True)
