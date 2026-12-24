from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
pages = {'/': 'MAT2040.html', '/MAT2040.html': 'MAT2040.html',
         '/MAT2040-Final-Cheat-Sheet.html': 'MAT2040-Final-Cheat-Sheet.html'}

class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in pages:
            self.send_error(404)
            return
        page = root / pages[self.path]
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(page.stat().st_size))
        self.send_header('Cache-Control', 'no-cache')
        self.end_headers()
        with page.open('rb') as stream:
            shutil.copyfileobj(stream, self.wfile)

    def log_message(self, *args):
        pass

ThreadingHTTPServer(('127.0.0.1', 8042), Preview).serve_forever()
