"""Shared, quiet static-export server for the optional Playwright checks."""
import functools
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'out'


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            pass  # Navigation can cancel in-flight image requests.


def start_export_server():
    (ROOT / '.test-output').mkdir(exist_ok=True)
    external = os.environ.get('ZODIAC_TEST_URL')
    if external:
        return None, external.rstrip('/')
    if not (OUTPUT / 'index.html').is_file():
        raise FileNotFoundError('Build the static export first with npm run build.')
    server = ThreadingHTTPServer(
        ('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(OUTPUT))
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f'http://127.0.0.1:{server.server_port}'


def stop_export_server(server):
    if server is not None:
        server.shutdown()
        server.server_close()
