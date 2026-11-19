#!/usr/bin/env python3
"""Clone the three source Anki packages with reviewed Indonesian prose.

Only visible prose outside pre/code/script/style is replaced. Original packages,
HTML markup, media, code, field identifiers and card templates remain untouched.
Locale-specific metadata IDs and note GUIDs allow both languages to coexist.
"""
from pathlib import Path
from html.parser import HTMLParser
import hashlib,html,json,sqlite3,tempfile,zipfile,re
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'resources/flash_cards';DEST=BASE/'id'
TRANSLATIONS=json.loads((DEST/'translations.json').read_text())
MEDIA_INFO=json.loads((DEST/'media-source.json').read_text())['images']
MEDIA_MAP={x['source_url']:x['media_name']for x in MEDIA_INFO}
CAPTION_INFO=json.loads((DEST/'diagram-captions.json').read_text())['diagrams']
CAPTIONS={x['media_name']:x['caption']for x in CAPTION_INFO if x.get('media_name')}
CAPTION_HTML='<br><span class="sdp-id-caption" style="display:block;font-size:0.85em;line-height:1.45;text-align:left;margin-top:0.35em">Keterangan: {}</span>'
class Data(HTMLParser):
 def __init__(self,source):
  super().__init__(convert_charrefs=False);self.source=source;self.offsets=[0];self.depth=0;self.edits=[];self.seen=[];self.media=set();self.captions=0
  for i,c in enumerate(source):
   if c=='\n':self.offsets.append(i+1)
  self.feed(source)
 def handle_starttag(self,t,a):
  if t in ('pre','code','script','style'):self.depth+=1
  if t=='img' and dict(a).get('src') in MEDIA_MAP:
   original=dict(a)['src'];name=MEDIA_MAP[original];line,col=self.getpos();start=self.offsets[line-1]+col;tag=self.get_starttag_text();m=re.search(r'(\ssrc\s*=\s*)([\"\'])(.*?)\2',tag,re.S)
   assert m and m.group(3)==original
   self.edits.append((start+m.start(3),start+m.end(3),name));self.media.add(name)
   if name in CAPTIONS:
    end=start+len(tag);close=re.match(r'\s*</a>',self.source[end:])
    if close:end+=close.end()
    self.edits.append((end,end,CAPTION_HTML.format(html.escape(CAPTIONS[name]))));self.captions+=1
 def handle_endtag(self,t):
  if t in ('pre','code','script','style'):self.depth=max(0,self.depth-1)
 def handle_data(self,text):
  if self.depth or text not in TRANSLATIONS:return
  line,col=self.getpos();start=self.offsets[line-1]+col;assert self.source[start:start+len(text)]==text
  self.edits.append((start,start+len(text),html.escape(TRANSLATIONS[text],quote=False)));self.seen.append(text)
 def translated(self):
  s=self.source
  for a,b,t in reversed(self.edits):s=s[:a]+t+s[b:]
  return s
class Plain(HTMLParser):
 def __init__(self,s):super().__init__(convert_charrefs=True);self.parts=[];self.feed(s)
 def handle_data(self,s):self.parts.append(s)
 def text(self):return ''.join(self.parts)
reports=[];all_new_ids=set();all_new_guids=set();seen=set();release_seconds=int(json.loads((DEST/'release.json').read_text())['modified_epoch'])
for source in sorted(BASE.glob('*.apkg')):
 with zipfile.ZipFile(source)as zin:
  collection=zin.read('collection.anki2');media={x.filename:zin.read(x.filename)for x in zin.infolist()if x.filename!='collection.anki2'}
 with tempfile.TemporaryDirectory(prefix='id-anki-')as temp:
  db=Path(temp)/'collection.anki2';db.write_bytes(collection);conn=sqlite3.connect(db);col=conn.execute('SELECT models,decks,dconf,conf FROM col').fetchone();models,decks,dconf,conf=map(json.loads,col);notes=conn.execute('SELECT id,guid,mid,flds FROM notes ORDER BY id').fetchall();cards=conn.execute('SELECT id,nid,did,odid FROM cards ORDER BY id').fetchall();mapping={}
  def remap(kind,old):
   key=(kind,int(old))
   if key not in mapping:
    ident=1794960000000+int(hashlib.sha256((source.name+':id:'+kind+':'+str(old)).encode()).hexdigest()[:12],16)%3600000
    while ident in all_new_ids:ident+=1
    all_new_ids.add(ident);mapping[key]=ident
   return mapping[key]
  newmodels={}
  for key,model in models.items():
   ident=remap('model',key);model['id']=ident;model['name']+=' — Indonesia'
   if model.get('did')is not None and str(model['did'])in decks:model['did']=remap('deck',model['did'])
   newmodels[str(ident)]=model
  newdconf={}
  for key,config in dconf.items():
   ident=remap('deck-config',key);config['id']=ident;config['name']+=' — Indonesia';newdconf[str(ident)]=config
  newdecks={}
  for key,deck in decks.items():
   ident=remap('deck',key);deck['id']=ident;deck['name']+=' — Indonesia'
   if 'conf'in deck:deck['conf']=remap('deck-config',deck['conf'])
   newdecks[str(ident)]=deck
  for key in ('curDeck','curModel'):
   if key in conf:
    kind='deck'if key=='curDeck'else'model';conf[key]=str(remap(kind,conf[key]))if isinstance(conf[key],str)else remap(kind,conf[key])
  if 'activeDecks'in conf:conf['activeDecks']=[remap('deck',x)for x in conf['activeDecks']]
  detail=[];package_media=set();package_captions=[0]
  for old_id,guid,mid,flds in notes:
   new_id=remap('note',old_id);new_guid='id'+hashlib.sha256((source.name+':'+guid).encode()).hexdigest()[:12];assert new_guid not in all_new_guids;all_new_guids.add(new_guid);translated=[]
   for field in flds.split('\x1f'):
    parser=Data(field);translated.append(parser.translated());seen.update(parser.seen);package_media.update(parser.media);package_captions[0]+=parser.captions
   joined='\x1f'.join(translated);first=Plain(translated[0]).text();csum=int(hashlib.sha1(first.encode()).hexdigest()[:8],16)
   conn.execute('UPDATE notes SET id=?,guid=?,mid=?,flds=?,sfld=?,csum=?,mod=?,usn=-1 WHERE id=?',(new_id,new_guid,remap('model',mid),joined,first,csum,release_seconds,old_id))
   detail.append({'source_note_id':old_id,'id_note_id':new_id,'source_guid':guid,'id_guid':new_guid,'source_model_id':mid,'id_model_id':remap('model',mid),'fields':len(translated)})
  for old_id,nid,did,odid in cards:
   new_id=remap('card',old_id);conn.execute('UPDATE cards SET id=?,nid=?,did=?,odid=? WHERE id=?',(new_id,remap('note',nid),remap('deck',did),remap('deck',odid)if odid else 0,old_id));conn.execute('UPDATE revlog SET cid=? WHERE cid=?',(new_id,old_id))
  conn.execute('UPDATE col SET models=?,decks=?,dconf=?,conf=?,mod=?,scm=?',(json.dumps(newmodels),json.dumps(newdecks),json.dumps(newdconf),json.dumps(conf),release_seconds*1000,release_seconds*1000));conn.commit();assert conn.execute('PRAGMA integrity_check').fetchone()[0]=='ok';conn.close()
  media_index=json.loads(media.get('media',b'{}'));next_index=max([int(k)for k in media_index]+[-1])+1
  original_media=dict(media)
  for name in sorted(package_media):
   key=str(next_index);next_index+=1;media_index[key]=name;media[key]=(DEST/'media'/name).read_bytes()
  media['media']=json.dumps(media_index,ensure_ascii=False).encode()
  target=DEST/(source.stem+'-id.apkg')
  with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED)as zout:
   zout.writestr('collection.anki2',db.read_bytes())
   for name,data in media.items():zout.writestr(name,data)
  with zipfile.ZipFile(target)as z:
   assert all(z.read(name)==data for name,data in media.items())
   assert all(z.read(name)==data for name,data in original_media.items()if name!='media')
  reports.append({'source':str(source.relative_to(ROOT)),'translation':str(target.relative_to(ROOT)),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'translation_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'notes':len(notes),'cards':len(cards),'original_embedded_media_unchanged':True,'offline_images_embedded':len(package_media),'diagram_captions':package_captions[0],'media_src_repair':'Remote img[src] replaced with byte-identical source-image embeddedmedia; cited hyperlinks unchanged','caption_addition':'Indonesian diagram captions from diagram-captions.json appended after the image inside each affected answer field; note GUIDs, IDs, templates, CSS, code and original media unchanged','sqlite_integrity':'ok','id_mapping':detail,'all_metadata_ids':{f'{kind}:{old}':new for (kind,old),new in mapping.items()}})
assert seen==set(TRANSLATIONS),(len(seen),len(TRANSLATIONS),set(TRANSLATIONS)-seen)
(DEST/'TRANSLATION_QA.json').write_text(json.dumps({'language':'id','source_commit':'ae9bbd7b02d90b9866215de185217d33f39ab733','text_nodes':len(seen),'packages':reports,'metadata_policy':'Deterministic locale-specific deck/model/config/note/card IDs and note GUIDs; source packages unchanged; original media and templates unchanged; offline source images added with documented img src repair; documented Indonesian captions appended for diagram images.','human_review':False,'native_import_validation':'pending'},ensure_ascii=False,indent=2)+'\n')
print(f'Built {len(reports)} independent Indonesian packages; {sum(x["notes"]for x in reports)} notes, {len(seen)} translated prose nodes; all source images embedded offline; original media unchanged; SQLite integrity passed.')
