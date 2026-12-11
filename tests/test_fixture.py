from http.client import HTTPConnection
from http.server import HTTPServer
from threading import Thread
import unittest

from burp_lab.__main__ import Handler, response


class FixtureTests(unittest.TestCase):
    def test_baseline_and_hardened_bodies_match(self):
        baseline = response("/baseline")
        hardened = response("/hardened")
        self.assertEqual(baseline[2], hardened[2])
        self.assertNotIn("Content-Security-Policy", baseline[1])
        self.assertIn("frame-ancestors 'none'", hardened[1]["Content-Security-Policy"])
        self.assertEqual(response("/missing")[0], 404)

    def test_wire_observation(self):
        try:
            server = HTTPServer(("127.0.0.1", 0), Handler)
        except PermissionError:
            self.skipTest("loopback sockets are unavailable")
        with server:
            thread = Thread(target=server.serve_forever)
            thread.start()
            connection = HTTPConnection("127.0.0.1", server.server_port, timeout=3)
            try:
                for route, expected in [("/baseline", None), ("/hardened", "nosniff")]:
                    connection.request("GET", route)
                    with connection.getresponse() as received:
                        self.assertEqual(received.status, 200)
                        self.assertEqual(received.getheader("X-Content-Type-Options"), expected)
                        received.read()
            finally:
                connection.close()
                server.shutdown()
                thread.join()
