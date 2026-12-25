import http.server, urllib.parse, json
class H(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path=="/subscribe":
            n=int(self.headers.get("Content-Length",0)); body=urllib.parse.parse_qs(self.rfile.read(n).decode())
            with open("subscribers.jsonl","a") as f: f.write(json.dumps({"email":body.get("email",[""])[0]})+"\n")
            self.send_response(303); self.send_header("Location","/landing/thank-you.html"); self.end_headers()
    def log_message(self,*a): pass
http.server.ThreadingHTTPServer(("127.0.0.1",8091),H).serve_forever()
