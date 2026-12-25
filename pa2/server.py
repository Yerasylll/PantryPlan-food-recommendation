from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from view import page

class Handler(BaseHTTPRequestHandler):
    def respond(self, fields):
        try:
            out = page(**fields).encode()
        except (ValueError,TypeError):
            self.send_error(400,'Check ingredient labels and plan')
            return
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def do_GET(self):
        self.respond({})

    def do_POST(self):
        n = self.headers.get('Content-Length','')
        if not n.isdecimal() or len(n)>5 or int(n)>4096:
            return self.send_error(413)
        fields = parse_qs(self.rfile.read(int(n)).decode(errors='replace'),keep_blank_values=True)
        self.respond({k:v[0] for k,v in fields.items()})

if __name__=='__main__':
    HTTPServer(('127.0.0.1',8091),Handler).serve_forever()
