#!/usr/bin/env python
"""A minimal, blocking OSC UDP server."""

try:
    import socket
except ImportError:
    import usocket as socket

try:
    import logging
except ImportError:
    import uosc.compat.fakelogging as logging

if __debug__:
    from uosc.compat.socketutil import get_hostport

from uosc.server import handle_osc


log = logging.getLogger("uosc.minimal_server")
DEFAULT_ADDRESS = '0.0.0.0'
DEFAULT_PORT = 9001
MAX_DGRAM_SIZE = 1472


def run_server(saddr, port, handler=handle_osc):
    pass


def main(args=None):
    pass


if __name__ == '__main__':
    import sys
    sys.exit(main() or 0)
