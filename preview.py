from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import subprocess, os
from pathlib import Path
from os import chdir
chdir(Path(__file__).resolve().parent/'public')
site='https://how-to-love.pages.dev'
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,data,mime='application/json'):
  self.send_response(status);self.send_header('Content-Type',mime+'; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_GET(self):
  p=self.path.split('?')[0]
  if p not in ['/','/index.html','/gift.html']:return self.send_error(404)
  self.reply(200,Path(p[1:] or 'index.html').read_bytes(),'text/html')
 def do_POST(self):
  n=int(self.headers.get('Content-Length','0'))
  if self.path!='/api' or self.headers.get('Origin')!='http://127.0.0.1:8876' or not 0<n<=65536:return self.send_error(403)
  try:
   if os.getenv('DEEPSEEK_API_KEY'):
    body=subprocess.check_output(['node','../local.mjs'],input=self.rfile.read(n),timeout=54)
   else:
    body=subprocess.check_output(['curl','-sS','--max-time','54','-H','Content-Type: application/json','-H','Origin: '+site,'--data-binary','@-','-w','%{http_code}',site+'/api'],input=self.rfile.read(n))
   self.reply(int(body[-3:]),body[:-3])
  except Exception as err:print(err,flush=True);self.reply(502,b'{"error":"Preview connection failed"}')
ThreadingHTTPServer(('127.0.0.1',8876),Handler).serve_forever()
