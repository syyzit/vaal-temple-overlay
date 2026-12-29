import socket, sys, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import single


class Server(ThreadingHTTPServer):
    allow_reuse_address = False     # same as in temple.py


def answers(body):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass
    return Handler


class Single(unittest.TestCase):
    def setUp(self):
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            self.port = min(s.getsockname()[1], 65000)

    def run_server(self, body):
        server = Server(('127.0.0.1', self.port), answers(body))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(lambda: (server.shutdown(), server.server_close()))

    def start(self):
        server = single.serve(self.port, lambda n: Server(('127.0.0.1', n), answers(b'')))
        if server:
            self.addCleanup(server.server_close)
        return server and server.server_address[1]

    def test_free_port(self):
        self.assertEqual(self.start(), self.port)

    def test_other_program_on_the_port(self):
        self.run_server(b'<title>flame</title>')
        self.assertGreater(self.start(), self.port)

    def test_silent_program_on_the_port(self):
        s = socket.socket()
        self.addCleanup(s.close)
        s.bind(('127.0.0.1', self.port))
        s.listen()
        self.assertGreater(self.start(), self.port)

    def test_overlay_on_the_port(self):
        with open('bridge.js', 'rb') as f:
            self.run_server(f.read())
        self.assertIsNone(self.start())

    @unittest.skipUnless(sys.platform == 'win32', 'Windows only')
    def test_only_one(self):
        lock = single.only_one('VaalTempleOverlayTest')
        self.assertTrue(lock)
        self.assertIsNone(single.only_one('VaalTempleOverlayTest'))
        lock.Close()
        self.assertTrue(single.only_one('VaalTempleOverlayTest'))


if __name__ == '__main__':
    unittest.main()
