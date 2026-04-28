# -*- coding: utf-8 -*-
"""OSC client running in a separate thread.

Communicates with the main thread via a queue. Provides the same API as the
non-threaded client, with a few threading-related extensions:

    from uosc.threadedclient import ThreadedClient

    # start=True starts the thread immediately
    osc = ThreadedClient('192.168.0.42', 9001, start=True)

    # if the OSC message can not placed in the queue within timeout
    # raises a queue.Full error
    osc.send('/pi', 3.14159, timeout=1.0)
    # Stops and joins the thread and closes the client socket
    osc.close()

"""

import logging
import threading

try:
    import queue
except ImportError:
    import Queue as queue

from uosc.client import Client


log = logging.getLogger(__name__)


class ThreadedClient(threading.Thread):
    def __init__(self, host, port=None, start=False, timeout=3.0):
        pass

    def run(self, *args, **kw):
        pass

    def send(self, addr, *args, **kw):
        pass

    def close(self, **kw):
        pass

    def __enter__(self):
        pass

    def __exit__(self, *args):
        pass
