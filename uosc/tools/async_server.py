#!/usr/bin/env python
"""Run an OSC server with asynchroneous I/O handling via the uasync framwork.

Note: you can run this with the unix port from the root directory of the
repo like this:

With micropython (unix port)

    MICROPYPATH=".frozen:$(pwd).$(pwd)/examples" micropython uosc/tools/async_server.py -v

With CPython (or PyPy etc.)

    PYTHONPATH="$(pwd)" python -m uosc.tools.async_server.py -v

Then send OSC messages to localhost port 9001, for example with oscsend::

    oscsend localhost 9001 /foo ifs $i 3.141 "hello world!"

"""

try:
    import socket
except ImportError:
    import usocket as socket

try:
    import select
except ImportError:
    import uselect as select

try:
    import asyncio
except ImportError:
    import uasyncio as asyncio

from uosc.server import handle_osc

if __debug__:
    from uosc.compat.socketutil import get_hostport

try:
    import logging
except ImportError:
    import uosc.compat.fakelogging as logging


log = logging.getLogger("uosc.async_server")
DEFAULT_ADDRESS = '0.0.0.0'
DEFAULT_PORT = 9001
MAX_DGRAM_SIZE = 1472


class UDPServer:
    def __init__(self, poll_timeout=1, max_packet_size=MAX_DGRAM_SIZE, poll_interval=0.0):
        pass

    def close(self):
        pass

    async def serve(self, host, port, cb, **params):
        # bind instance attributes to local vars
        pass


async def serve_request(sock, data, caddr, **params):
    pass


class Counter:
    def __init__(self, debug=False):
        pass

    def __call__(self, t, msg):
        pass


def main():
    pass


if __name__ == '__main__':
    import sys
    sys.exit(main() or 0)
