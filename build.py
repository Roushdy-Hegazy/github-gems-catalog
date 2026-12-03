import json,os,urllib.request,datetime,html
tok=open(os.environ["TOKF"]).read().strip()
def api(p):
    r=urllib.request.Request("https://api.github.com"+p,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"catalog"})
    return json.load(urllib.request.urlopen(r))
items=json.load(open("data.json"))
for it in items:
    try:
        d=api("/repos/"+it["repo"])
        it.update(stars=d["stargazers_count"],updated=d["pushed_at"][:10],archived=d["archived"],url=d["html_url"])
    except Exception as e:
        it.setdefault("stars",0);it.setdefault("updated","?");it["url"]="https://github.com/"+it["repo"];print("ERR",it["repo"],e)
items.sort(key=lambda x:-x["stars"])
for i,it in enumerate(items,1): it["rank"]=i
today=datetime.date.today().isoformat()
cats={"ads":("📢 الإعلانات","Ads"),"marketing":("💼 بيزنس وتسويق","Business & marketing"),"coding":("💻 برمجة ومهارات","Coding & skills"),"leads":("🎯 ليدز ومبيعات ومحتوى","Leads, sales & content")}
json.dump(items,open("catalog.json","w"),ensure_ascii=False,indent=1)
L=["# فهرس مشاريع GitHub القوية | Strong GitHub Projects Catalog","",f"آخر تحديث / Last updated: {today}. النجوم والترتيب تتحدث يومياً. Stars and ranks refresh daily.","",
"> ⚠️ المشاريع لم تُجرَّب. اقرأ الكود قبل التثبيت. Projects are untested: read the code before installing.","",
"## الترتيب العام | Overall ranking","","| # | Project | ⭐ Stars | Updated | Category |","|---|---|---|---|---|"]
for it in items: L.append(f"| {it['rank']} | [{it['repo']}]({it['url']}) | {it['stars']:,} | {it['updated']} | {cats[it['cat']][1]} |")
for c,(a,e) in cats.items():
    L+=["",f"## {a} | {e}",""]
    for it in [x for x in items if x["cat"]==c]:
        L+=[f"### #{it['rank']} [{it['repo']}]({it['url']}) ⭐ {it['stars']:,}","",it["ar"],"",it["en"],"",f"Last updated: {it['updated']}"]
        if it["caution"]: L+=["",f"⚠️ {it['ar_caution']}","",f"⚠️ Caution: {it['caution']}"]
        L.append("")
L+=["---","Descriptions are short summaries, not endorsements. Star counts come from the GitHub API."]
open("README.md","w").write("\n".join(L)+"\n")
H=["<!doctype html><html lang=ar dir=rtl><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>فهرس مشاريع GitHub القوية</title><meta name=description content='فهرس مرتب بالنجوم لمشاريع GitHub المفيدة للأعمال والتسويق والبرمجة'><style>body{font-family:system-ui,sans-serif;max-width:800px;margin:auto;padding:1rem;line-height:1.7}.c{border:1px solid #ccc;border-radius:8px;padding:.8rem;margin:.8rem 0}.w{color:#9a5b00}</style></head><body>",
f"<h1>فهرس مشاريع GitHub القوية</h1><p>آخر تحديث: {today}. المشاريع لم تُجرَّب، اقرأ الكود قبل التثبيت.</p>"]
for it in items:
    H.append(f"<div class=c><h2>#{it['rank']} <a href='{it['url']}'>{html.escape(it['repo'])}</a> ⭐ {it['stars']:,}</h2><p>{html.escape(it['ar'])}</p><p dir=ltr>{html.escape(it['en'])}</p><small>{cats[it['cat']][0]} · updated {it['updated']}</small>")
    if it["caution"]: H.append(f"<p class=w>⚠️ {html.escape(it['ar_caution'])}</p>")
    H.append("</div>")
H.append("</body></html>")
open("index.html","w").write("\n".join(H))
print(json.dumps([(i['rank'],i['repo'],i['stars']) for i in items]))
