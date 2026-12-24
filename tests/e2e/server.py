"""Serves site/ for the browser proof: python3 tests/e2e/server.py <directory> <port>.

`python3 -m http.server` queues only 5 connections. The suite opens many pages
at once, and a dropped connection shows up as "Failed to fetch" in a random
test. This is the same server with a longer queue.
"""

import functools
import socket
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Server(ThreadingHTTPServer):
    request_queue_size = 128
    address_family = socket.AF_INET6

    def server_bind(self):
        # Answer on 127.0.0.1 too: `localhost` can mean either address.
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        super().server_bind()


if __name__ == "__main__":
    directory, port = sys.argv[1], int(sys.argv[2])
    handler = functools.partial(SimpleHTTPRequestHandler, directory=directory)
    Server(("::", port), handler).serve_forever()
