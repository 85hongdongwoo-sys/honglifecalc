import json,os,re,sys,urllib.request
out=sys.argv[2];os.makedirs(out,exist_ok=True);B='https://honglifecalc.com'
g=lambda u:urllib.request.urlopen(urllib.request.Request(B+u,headers={'User-Agent':'Mozilla/5.0 hl-inventory'}),timeout=60).read().decode('utf-8')
sm=re.findall(r'<loc>'+B+r'([^<]*)',g('/sitemap.xml'))
CC='ae ar arg at au be br ca ch cl co de dk eg en es fr hi id ie in it jp ko mx my ng nl no nz pe ph pl pt ru se sg tr tw uk us vn za zh'.split()
json.dump({'sitemap':sm,'search':{c:json.loads(g('/assets/search/%s.json'%c)) for c in CC}},open(os.path.join(out,'q.json'),'w'),ensure_ascii=False)
