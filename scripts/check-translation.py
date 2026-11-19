#!/usr/bin/env python3
"""Check pinned sources and actual generated Indonesian HTML/downloads."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,urljoin,unquote
from collections import Counter
import argparse,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser();p.add_argument('site',type=Path);a=p.parse_args();SITE=a.site.resolve();QA=json.loads((ROOT/'TRANSLATION_QA.json').read_text());MOUNT='/system-design-primer/'
class Page(HTMLParser):
 def __init__(self,s):super().__init__(convert_charrefs=True);self.lang=None;self.ids=set();self.urls=[];self.code=[];self.heads=[];self.inmain=False;self.incode=False;self.current=[];self.feed(s)
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if t=='html':self.lang=d.get('lang')
  if 'id'in d:self.ids.add(d['id'])
  if t=='main':self.inmain=True
  if self.inmain and re.fullmatch('h[1-6]',t):self.heads.append(t)
  if self.inmain and t=='code':self.incode=True;self.current=[]
  for key in ('href','src','poster'):
   if key in d:self.urls.append(d[key])
 def handle_data(self,s):
  if self.incode:self.current.append(s)
 def handle_endtag(self,t):
  if t=='code'and self.incode:self.code.append(''.join(self.current));self.incode=False
  if t=='main':self.inmain=False
cache={}
def load(p):
 p=p.resolve()
 if p not in cache:cache[p]=Page(p.read_text())
 return cache[p]
rows=[];links=0
for x in QA['native_source_expectations']:
 assert hashlib.sha256((ROOT/x['source']).read_bytes()).hexdigest()==x['source_sha256'],('source drift',x['source'])
 file=SITE/x['html'];assert file.is_file(),file;b=load(file);assert b.lang=='id',file
 sig=hashlib.sha256(json.dumps(sorted(Counter(b.code).items()),ensure_ascii=False,separators=(',',':')).encode()).hexdigest();assert sig==x['source_code_sha256'],('rendered code changed',x['html'])
 assert set(x['source_heading_ids'])<=b.ids,('lost original anchors',x['html'],set(x['source_heading_ids'])-b.ids)
 assert b.heads==x['source_heading_levels'],('heading structure',x['html'])
 rows.append({'html':x['html'],'code_nodes':len(b.code),'anchors':len(x['source_heading_ids'])})
for rel in ['index.html']+([ 'id/diagram-labels/index.html']if(SITE/'id/diagram-labels/index.html').exists()else[]):
 assert load(SITE/rel).lang=='id',rel
for rel in [x['html']for x in QA['native_source_expectations']]+['index.html']+(['id/diagram-labels/index.html']if(SITE/'id/diagram-labels/index.html').exists()else[]):
 for url in load(SITE/rel).urls:
  parsed=urlsplit(url)
  if parsed.scheme or parsed.netloc:continue
  resolved=urlsplit(urljoin('https://preview.invalid'+MOUNT+rel,url));path=unquote(resolved.path);assert path.startswith(MOUNT),('escapes project',rel,url,path)
  dest=SITE/path[len(MOUNT):]
  if dest.is_dir():dest=dest/'index.html'
  assert dest.is_file(),('broken local URL',rel,url,dest)
  if resolved.fragment and dest.suffix=='.html':assert unquote(resolved.fragment)in load(dest).ids,('broken anchor',rel,url)
  links+=1
for x in json.loads((ROOT/'TRANSLATION_NOTEBOOK_QA.json').read_text()):
 source=json.loads((ROOT/x['source']).read_text());target=json.loads((ROOT/x['translation']).read_text());assert[c for c in source['cells']if c['cell_type']=='code']==[c for c in target['cells']if c['cell_type']=='code'],x['translation']
for x in json.loads((ROOT/'resources/flash_cards/id/TRANSLATION_QA.json').read_text())['packages']:
 path=ROOT/x['translation'];assert hashlib.sha256(path.read_bytes()).hexdigest()==x['translation_sha256'];assert(SITE/x['translation']).is_file(),x['translation']
print(f'PASS: {len(rows)} full source/render pairs; {sum(x["code_nodes"]for x in rows)} code nodes; {sum(x["anchors"]for x in rows)} original anchors; {links} local URLs; 6 notebook code/output identities; 3 Anki downloads')
