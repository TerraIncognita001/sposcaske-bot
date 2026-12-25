#!/usr/bin/env python3
"""topics.py — what to make next: find candidates, judge each on a scale of 1 to 10, keep the list (v1.03).

    python topics.py --scout 20        ask for 20 new candidates, check them, judge them, merge into data/backlog.json
    python topics.py --rejudge         judge the topics already on the list that have no score yet
    python topics.py --show            print the list

One candidate goes through: prompts/scout.txt (Gemini proposes subjects that fit the profile of the genre's most
watched videos) -> Wikipedia and Commons (the article exists, it has facts, its picture is free and large enough)
-> prompts/judge.txt (Gemini LOOKS at the picture and scores six things: gaze, darkness and one figure, the flip,
threat without violence, "you", a story with a name; total 1-10, and the ANGLE the video should take).
writer.py makes only topics of 7 and more, the highest first, and builds the script on the judge's angle.
"""
import argparse, base64, json, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import sources
from writer import gemini

BACKLOG, USED = ROOT / "data/backlog.json", ROOT / "data/used.json"
CACHE = ROOT / "data/cache"    # v1.31 (Andrii, Dec 24: 'так, кешуй факти й картинки при scout'): the night writer reads a topic's facts and picture here, Wikimedia blocks its cloud IP
MAKE, KEEP, MIN_WIDTH = 6, 5, 1800    # v1.26 (Andrii, Nov 29: Р29 «так, роби (в)»): the bot makes topics of 6 and more (was 7): no topic of 7+ was left
KEYS = ("G", "D", "F", "T", "Y", "S")
LIMIT = {"G": 2, "D": 2, "F": 2, "T": 2, "Y": 1, "S": 1}


# v1.26 (Р29, «так, роби (в)»): the scout also takes candidates from the lists of works of the great masters on
# Wikipedia, not only from Gemini's memory of the dark genre (40 of Gemini's candidates gave one topic of 7+ on Nov 29).
MASTER_LISTS = {                                                       # v1.28 (Andrii, Nov 30: 'Так'): only the masters of the dark (the v1.27 test judged Monet 1, Bruegel 4)
    "List of works by Caravaggio": "Caravaggio", "List of works by Jusepe de Ribera": "Jusepe de Ribera",
    "List of works by Francisco Goya": "Francisco Goya", "List of paintings by Hieronymus Bosch": "Hieronymus Bosch",
    "List of paintings by Ilya Repin": "Ilya Repin", "List of works by Mikhail Vrubel": "Mikhail Vrubel",
    "List of works by Arnold Böcklin": "Arnold Böcklin", "List of works by Franz von Stuck": "Franz von Stuck",
    "List of works by Jean-Léon Gérôme": "Jean-Léon Gérôme", "List of works by Eugène Delacroix": "Eugène Delacroix",
    "List of works by Théodore Géricault": "Théodore Géricault", "List of works by Gustave Doré": "Gustave Doré",
    "List of works by William Blake": "William Blake",
    # v1.33 (Andrii, Dec 24: 'Розшир список'): 23 more painters of the dark, each with at least one article left that passes the filter below
    **{f"Category:Paintings by {n}": n for n in (
        "Joseph Wright of Derby", "Henry Fuseli", "Edvard Munch", "Artemisia Gentileschi", "Orazio Gentileschi", "John Martin",
        "Albrecht Dürer", "Hans Holbein the Younger", "Matthias Grünewald", "Georges de La Tour", "Salvator Rosa", "Luca Giordano",
        "Paul Delaroche", "Alexandre Cabanel", "Gustave Moreau", "James Ensor", "John William Waterhouse", "Evelyn De Morgan",
        "Vasily Vereshchagin", "Nikolai Ge", "Vasily Surikov", "Vasily Perov", "Ivan Kramskoi")},
}
SKIP_LINK = re.compile(r"^(List of|Index of|Category:|Catalogue|Museum|Galler|National |Royal |Musée|Museo|Kunst|Rijks|Prado|Louvre|Hermitage|Uffizi|Metropolitan|Art Institute|[A-Z][a-z]+ (University|Church|Cathedral)\b)")


def list_candidates(n, have, seed, per_page=2):
    """n candidates from the masters' lists of works: links of the list pages that are not on the backlog yet.
    v1.27 (Andrii, Nov 30: 'Так'): the run of Nov 30 took all ten from one list (El Greco) and the judge refused all
    ten (seven stubs, a film, a city, a small picture). Now at most `per_page` a list, and each link is checked on
    Wikipedia BEFORE the judge (no Gemini request): an article of 6000+ bytes, in a category of paintings, prints,
    drawings or sculptures, with a lead picture of MIN_WIDTH px or more."""
    import random
    rnd, out = random.Random(seed), []
    pages = list(MASTER_LISTS)
    rnd.shuffle(pages)
    for page in pages:
        if len(out) >= n:
            break
        if page.startswith("Category:"):                               # v1.33: most painters have no list article, but a category of the articles on their paintings
            d = sources.api("en.wikipedia.org", action="query", list="categorymembers", cmtitle=page, cmnamespace=0, cmlimit="max")
            links = [m["title"] for m in (d or {}).get("query", {}).get("categorymembers", [])]
        else:
            d = sources.api("en.wikipedia.org", action="query", titles=page, redirects=1, prop="links", plnamespace=0, pllimit="max")
            links = [l["title"] for p in ((d or {}).get("query", {}).get("pages", {}) or {}).values() for l in p.get("links", [])]
        person = MASTER_LISTS[page]
        links = [t for t in links if t.lower() not in have and not SKIP_LINK.match(t) and person.split()[-1] != t.split()[-1] and len(t) >= 4
                 and not re.search(r"\((film|novel|opera|album|song|TV|book)\b", t)]
        rnd.shuffle(links)
        took = 0
        for i in range(0, min(len(links), 40), 10):                    # 10 titles a request: the categories fit in one answer
            if took >= per_page or len(out) >= n:
                break
            q = sources.api("en.wikipedia.org", action="query", titles="|".join(links[i:i + 10]), redirects=1, prop="info|pageimages|categories",
                            piprop="original", cllimit="max", clshow="!hidden")
            for p in ((q or {}).get("query", {}).get("pages", {}) or {}).values():
                cats = " ".join(c["title"] for c in p.get("categories", [])).lower()
                ok = (p.get("length", 0) >= 6000 and (p.get("original") or {}).get("width", 0) >= MIN_WIDTH
                      and re.search(r"paintings|prints|drawings|sculptures|engravings|etchings|frescos|altarpieces", cats))
                if ok and took < per_page and len(out) < n and p["title"].lower() not in have:
                    out.append({"wikipedia": p["title"], "kind": "artwork", "person": person, "why": f"from {page}"})
                    have.add(p["title"].lower())                       # v1.28: one article linked from two lists is taken once
                    took += 1
    return out


def slug(title, person):
    s = re.sub(r"\s*\(.*?\)", "", title).lower()
    last = (person or "").split()[-1].lower() if person else ""
    return re.sub(r"[^a-z0-9]+", "-", f"{s} {last}".encode("ascii", "ignore").decode()).strip("-")[:48]


def judge(topic, work):
    """Facts + the picture -> the judge's JSON, or (None, reason) when the candidate cannot be used at all."""
    facts, image, qid, title = sources.wikipedia(topic["wikipedia"])
    image, note = sources.work_image(qid, image)                        # v1.33: the work's own picture (Wikidata P18) wins
    if note:
        print(f"check: {topic['wikipedia']}: {note}")
    if len(facts) < 8 or not image:
        return None, f"Wikipedia: {len(facts)} fact sentences, picture {image}"
    lic = sources.licence([image]).get(image.replace("_", " "))
    if not lic or not sources.free(lic[0]):
        return None, f"the picture is not free ({lic[0] if lic else 'licence unknown'})"
    info = sources.api("commons.wikimedia.org", action="query", titles="File:" + image, prop="imageinfo", iiprop="size")
    width = next(iter((info or {}).get("query", {}).get("pages", {}).values()), {}).get("imageinfo", [{}])[0].get("width", 0)
    if width < MIN_WIDTH:
        return None, f"the picture is only {width} px wide"
    jpg = Path(work) / "judge.jpg"
    code, _ = sources.curl("https://commons.wikimedia.org/wiki/Special:FilePath/" + sources.urllib.parse.quote(image) + "?width=1600", jpg)    # v1.31: 1600 (was 1280), the size the night writer looks at, kept in the cache
    if code != 200:
        return None, f"the picture did not download ({code})"
    prompt = (ROOT / "prompts/judge.txt").read_text(encoding="utf-8") + f"\n\nCANDIDATE  {title} ({topic['kind']})\n\nFACTS\n" + "\n".join(f"{i + 1}. {s}" for i, s in enumerate(facts[:25]))
    ok = lambda d: isinstance(d.get("scores"), dict) and all(k in d["scores"] for k in KEYS)
    j = gemini(prompt, ok, extra=[{"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(jpg.read_bytes()).decode()}}], purpose="judge")
    sc = {k: max(0, min(LIMIT[k], int(j["scores"][k]))) for k in KEYS}                 # the code adds up, not the model
    total = 0 if j.get("disqualified") else max(1, sum(sc.values()))
    if total >= MAKE:                                                   # v1.31: a topic the bot will make -> its facts and picture to data/cache
        cache_put(topic["id"], facts, image, qid, title, lic[0], jpg)
    return dict(topic, wikipedia=title, wikidata=qid, picture=image, picture_px=width, score=total, scores=sc, reasons=j.get("reasons", {}),
                character=j.get("character", {}), angle=j.get("angle") if total >= KEEP else None, disqualified=j.get("disqualified")), None


def cache_put(tid, facts, image, qid, title, licence, jpg):
    """v1.31: data/cache/<id>/facts.json (the article's facts, picture, Wikidata id, title, licence) + lead.jpg (1600 px)."""
    d = CACHE / tid
    d.mkdir(parents=True, exist_ok=True)
    from PIL import Image                                             # v1.32: always a JPEG of at most 1600 px (Commons gave Millais' PNG at full size, 12 MB)
    im = Image.open(jpg).convert("RGB")
    im.thumbnail((1600, 1600 * 4))
    im.save(d / "lead.jpg", "JPEG", quality=90)
    (d / "facts.json").write_text(json.dumps({"facts": facts, "image": image, "wikidata": qid, "title": title, "license": licence,
                                              "cached": time.strftime("%Y-%m-%d"), "checked": True}, indent=1, ensure_ascii=False), encoding="utf-8")    # v1.33: checked = the picture is the work's P18


def cache_fill(b, used, work):
    """v1.31: every topic the bot will make that has no cache yet gets one (on the runner Wikimedia answers; in the
    night writer's cloud it answers 429); the cache of a used topic is removed, so the public repository stays small."""
    for t in b["topics"]:
        d = CACHE / t["id"]
        if t["id"] in used:
            if d.exists():
                for f in d.iterdir():
                    f.unlink()
                d.rmdir()
                print(f"cache: removed {t['id']} (used)")
            continue
        if t.get("hold") and d.exists():                                 # v1.32: a topic on hold is not made: no cache
            for f in d.iterdir():
                f.unlink()
            d.rmdir()
            print(f"cache: removed {t['id']} (on hold)")
            continue
        if t.get("hold") or (t.get("score") or 0) < MAKE:
            continue
        if (d / "facts.json").exists() and (d / "lead.jpg").exists() and (d / "lead.jpg").stat().st_size < 3e6:
            c = json.loads((d / "facts.json").read_text(encoding="utf-8"))
            if c.get("checked") or not c.get("wikidata"):                # v1.33: a cache made before the picture check is checked once
                continue
            image, note = sources.work_image(c["wikidata"], c["image"])
            if not note:
                (d / "facts.json").write_text(json.dumps(dict(c, checked=True), indent=1, ensure_ascii=False), encoding="utf-8")
                continue
            print(f"check: {t['id']}: {note}; cached again")
        facts, image, qid, title = sources.wikipedia(t["wikipedia"])
        image = image or t.get("picture")
        image, note = sources.work_image(qid, image)                    # v1.33
        if note:
            print(f"check: {t['id']}: {note}")
            t["picture"] = image                                        # the backlog follows the work's own picture
        if len(facts) < 8 or not image:
            print(f"cache: {t['id']} not cached (Wikipedia gave {len(facts)} sentences, picture {image})")
            continue
        jpg = Path(work) / "cache.jpg"
        code, _ = sources.curl("https://commons.wikimedia.org/wiki/Special:FilePath/" + sources.urllib.parse.quote(image) + "?width=1600", jpg)
        if code != 200:
            print(f"cache: {t['id']} not cached (picture {code})")
            continue
        lic = sources.licence([image]).get(image.replace("_", " "))
        cache_put(t["id"], facts, image, qid, title, lic[0] if lic else "Public domain", jpg)
        print(f"cache: {t['id']} ({len(facts)} facts, {image})")


def load():
    b = json.loads(BACKLOG.read_text(encoding="utf-8"))
    return b, set(json.loads(USED.read_text(encoding="utf-8"))["used"])


def save(b):
    b["topics"].sort(key=lambda t: -(t.get("score") or 0))
    BACKLOG.write_text(json.dumps(b, indent=1, ensure_ascii=False), encoding="utf-8")


def show(b, used):
    print(f"{'score':5s} {'G D F T Y S':11s}  topic")
    for t in b["topics"]:
        sc = t.get("scores")
        mark = "made" if t["id"] in used else "MAKE" if (t.get("score") or 0) >= MAKE else "keep" if (t.get("score") or 0) >= KEEP else "drop" if t.get("score") is not None else "?"
        print(f"{str(t.get('score', '?')):>5s} {' '.join(str(sc[k]) for k in KEYS) if sc else '- - - - - -':11s}  [{mark}] {t['wikipedia']} | {(t.get('angle') or {}).get('detail', t.get('disqualified') or '')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scout", type=int, default=0)
    ap.add_argument("--rejudge", action="store_true")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--cache", action="store_true")                     # v1.31: only fill data/cache
    ap.add_argument("--work", default="work")
    a = ap.parse_args()
    b, used = load()
    work = ROOT / a.work
    work.mkdir(exist_ok=True)
    if a.rejudge:
        for i, t in enumerate(b["topics"]):
            if t.get("score") is None and t["id"] not in used:
                j, why = judge(t, work)
                b["topics"][i] = j or dict(t, score=0, disqualified=why)
                print(f"judged {t['wikipedia']}: {b['topics'][i]['score']}" + (f" ({why})" if why else ""))
                save(b)
        b, used = load()
    if a.scout:
        rejected = b.setdefault("rejected", [])                          # v1.29 (Andrii, Nov 30: 'так, роби запам'ятовування відхилених тем'): refused before judging, kept so
        have = {t["wikipedia"].lower() for t in b["topics"]} | {r["wikipedia"].lower() for r in rejected}    # neither Gemini nor the lists bring them again
        prompt = (ROOT / "prompts/scout.txt").read_text(encoding="utf-8").replace("{N}", str(a.scout)).replace("{AVOID}", "; ".join(sorted({t["wikipedia"] for t in b["topics"]} | {r["wikipedia"] for r in rejected})))
        n_gem = (a.scout + 1) // 2                                     # v1.26: half from Gemini, half from the masters' lists of works
        c = gemini(prompt.replace(f"Give {a.scout} candidates", f"Give {n_gem} candidates"), lambda d: isinstance(d.get("candidates"), list) and len(d["candidates"]) >= 3, purpose="scout")
        cands = c["candidates"][:n_gem] + list_candidates(a.scout - n_gem, set(have), len(b["topics"]))
        print(f"scout: {min(len(c['candidates']), n_gem)} candidates from Gemini, {len(cands) - min(len(c['candidates']), n_gem)} from the masters' lists of works")
        for cand in cands:
            if not cand.get("wikipedia") or cand["wikipedia"].lower() in have:
                continue
            t = {"id": slug(cand["wikipedia"], cand.get("person")), "kind": cand.get("kind", "artwork"), "wikipedia": cand["wikipedia"], "person": cand.get("person"), "why": cand.get("why")}
            j, why = judge(t, work)
            if j is None:
                print(f"rejected {cand['wikipedia']}: {why}")
                if not re.search(r"Gemini unavailable|timed out|download|licence unknown|Wikipedia: 0 fact", str(why)):    # v1.29: a refusal of the topic itself, not a passing failure
                    rejected.append({"wikipedia": cand["wikipedia"], "why": str(why)[:160], "on": time.strftime("%Y-%m-%d")})
                    have.add(cand["wikipedia"].lower())
                    save(b)
                continue
            if j["wikipedia"].lower() in have:
                continue
            have.add(j["wikipedia"].lower())
            b["topics"].append(j)
            print(f"judged {j['wikipedia']}: {j['score']}  {j['scores']}  {(j.get('angle') or {}).get('detail', j.get('disqualified') or '')}")
            save(b)
    save(b)
    if a.scout or a.rejudge or a.cache:
        b, used = load()
        cache_fill(b, used, work)                                       # v1.31
        save(b)                                                         # v1.33: a picture corrected by the check
    show(*load())
