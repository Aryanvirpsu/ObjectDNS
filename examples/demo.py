import tempfile, threading, json
from pathlib import Path
from objectdns.core import Registry, Client, serve, Ed25519PrivateKey, serialization

def run():
 with tempfile.TemporaryDirectory() as d:
  p=Path(d); key=Ed25519PrivateKey.generate(); pub=p/'pub'; pub.write_bytes(key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)); reg=Registry(p/'db'); a=p/'original.json'; a.write_text('{"balance":5000}'); alias='obj://demo/customers'; r=reg.publish(key,alias,a); oid=r['manifest']['id']; server=serve(p/'db',0); threading.Thread(target=server.serve_forever,daemon=True).start(); c=Client('http://127.0.0.1:'+str(server.server_port),pub,p/'checkpoint'); schema={'type':'object','required':['balance'],'properties':{'balance':{'type':'integer'}}}
  def read(): return json.load(c.open(alias,expected_id=oid,schema=schema))
  def reject(label):
   try: read()
   except Exception as e: print('PASS',label,type(e).__name__)
   else: raise AssertionError(label)
  try:
   assert read()=={'balance':5000}; print('PASS original')
   b=p/'moved.json'; a.rename(b); reg.publish(key,alias,b,'RELOCATE'); assert read()=={'balance':5000}; print('PASS relocation')
   b.write_text('{"balance":6000}'); reg.publish(key,alias,b,'UPDATE'); assert read()=={'balance':6000}; print('PASS authorized update')
   b.write_text('{"balance":0}'); reject('unauthorized replacement')
   b.write_text('{"balance":"invalid"}'); reg.publish(key,alias,b,'UPDATE'); reject('signed incompatible update')
   b.write_text('{"balance":6000}'); reg.db.execute('delete from records where generation>=3'); reg.db.commit(); reject('rollback')
  finally: server.shutdown(); server.server_close(); reg.db.close()
if __name__=='__main__': run()
