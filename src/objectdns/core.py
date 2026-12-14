import base64, hashlib, io, json, sqlite3, uuid, urllib.request, urllib.parse
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization
import jsonschema

def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(x): return hashlib.sha256(x).hexdigest()
def sign(key,m): return {'manifest':m,'signature':base64.b64encode(key.sign(canonical(m))).decode()}
def verify(pub,r): pub.verify(base64.b64decode(r['signature']),canonical(r['manifest']))
class Retired(ValueError):
 """The signed history ends in RETIRE: verified, but there is nothing to open."""
 def __init__(self,manifest):
  super().__init__('resource is retired'); self.manifest=manifest
class Registry:
 def __init__(self,db):
  self.db=sqlite3.connect(db); self.db.execute('create table if not exists records(id text, generation integer, alias text, record text, primary key(id,generation))'); self.db.commit()
 def history(self,ref):
  return [json.loads(r[0]) for r in self.db.execute('select record from records where id=? or alias=? order by generation',(ref,ref))]
 def publish(self,key,alias,path=None,kind='REGISTER'):
  if kind not in ('REGISTER','RELOCATE','UPDATE','RETIRE','RESTORE'): raise ValueError('unsupported transition')
  if (path is None)!=(kind=='RETIRE'): raise ValueError('every transition except RETIRE needs a path')
  location=sha256=None
  if path is not None:
   path=Path(path).resolve(); location,sha256=str(path),digest(path.read_bytes())
  with self.db:
   self.db.execute('begin immediate'); h=self.history(alias)
   if bool(h)==(kind=='REGISTER'): raise ValueError('invalid registration/transition')
   prev=h[-1] if h else None
   if prev and (prev['manifest']['transition']=='RETIRE')!=(kind=='RESTORE'): raise ValueError('restore needs a retired resource' if kind=='RESTORE' else 'resource is retired; only restore is allowed')
   if kind=='RELOCATE' and sha256!=prev['manifest']['sha256']: raise ValueError('relocation must preserve bytes')
   m=dict(protocol='objectdns/0.1',id=prev['manifest']['id'] if prev else 'obj:'+str(uuid.uuid4()),alias=prev['manifest']['alias'] if prev else alias,generation=len(h)+1,transition=kind,location=location,sha256=sha256,previous=digest(canonical(prev)) if prev else None)
   r=sign(key,m); self.db.execute('insert into records values(?,?,?,?)',(m['id'],m['generation'],m['alias'],json.dumps(r))); return r
def fetch_history(url,ref):
 with urllib.request.urlopen(url.rstrip('/')+'/resolve?'+urllib.parse.urlencode({'ref':ref}),timeout=5) as response: return json.load(response)
class Client:
 def __init__(self,url,public_key,checkpoint):
  self.url=url; self.pub=Ed25519PublicKey.from_public_bytes(Path(public_key).read_bytes()); self.checkpoint=Path(checkpoint)
 def history(self,ref):
  return fetch_history(self.url,ref)
 def open(self,ref,*,expected_id,schema=None):
  h=self.history(ref)
  if not h: raise ValueError('unknown resource')
  prev=None
  for i,r in enumerate(h,1):
   verify(self.pub,r); m=r['manifest']
   if m['protocol']!='objectdns/0.1' or m['id']!=expected_id or m['generation']!=i or m['previous']!=(digest(canonical(prev)) if prev else None): raise ValueError('invalid history')
   if i==1: allowed=('REGISTER',)
   elif prev['manifest']['transition']=='RETIRE': allowed=('RESTORE',)
   else: allowed=('UPDATE','RELOCATE','RETIRE')
   if m['transition'] not in allowed: raise ValueError('invalid transition')
   if m['transition']=='RETIRE' and (m['location'] is not None or m['sha256'] is not None): raise ValueError('invalid retirement')
   if i>1 and m['transition']=='RELOCATE' and m['sha256']!=prev['manifest']['sha256']: raise ValueError('invalid relocation')
   prev=r
  # Single-client checkpoint; production requires transactional durable storage.
  checkpoints=json.loads(self.checkpoint.read_text()) if self.checkpoint.exists() else {}
  old=checkpoints.get(expected_id)
  if old and (len(h)<old['generation'] or digest(canonical(h[old['generation']-1]))!=old['hash']): raise ValueError('rollback or fork')
  retired=m['transition']=='RETIRE'
  if not retired:
   data=Path(m['location']).read_bytes()
   if digest(data)!=m['sha256']: raise ValueError('resource integrity failed')
   if schema is not None: jsonschema.validate(json.loads(data),schema)
  # A retirement is checkpointed too, so dropping it later is caught as a rollback.
  checkpoints[expected_id]={'generation':len(h),'hash':digest(canonical(h[-1]))}; self.checkpoint.write_text(json.dumps(checkpoints))
  if retired: raise Retired(m)
  return io.BytesIO(data)
def serve(db,port):
 class Handler(BaseHTTPRequestHandler):
  def do_GET(self):
   u=urllib.parse.urlparse(self.path)
   if u.path!='/resolve': self.send_error(404); return
   ref=urllib.parse.parse_qs(u.query).get('ref',[''])[0]; reg=Registry(db)
   try: data=canonical(reg.history(ref))
   finally: reg.db.close()
   self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(data)
 return ThreadingHTTPServer(('127.0.0.1',port),Handler)
