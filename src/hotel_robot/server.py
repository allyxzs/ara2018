import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import AGENT, PORT, analyze, demo
from .web import PAGE
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,code,body,ctype="application/json"):
        data=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":AGENT,"porta":PORT}))
        elif self.path=="/api/demo": self._send(200,json.dumps(demo(),ensure_ascii=False))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/plan": return self._send(404,json.dumps({"error":"not found"}))
        try:
            n=int(self.headers.get("Content-Length") or 0)
            payload=json.loads(self.rfile.read(n) or b"{}")
            self._send(200,json.dumps(analyze(payload.get("items")),ensure_ascii=False))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
def serve():
    print(f"ARA 2018 at http://127.0.0.1:{PORT}",flush=True)
    ThreadingHTTPServer(("127.0.0.1",PORT),Handler).serve_forever()
