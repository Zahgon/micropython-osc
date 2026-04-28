# -*- coding: utf-8 -*-
#
#  uosc/client.py
#
"""Simple OSC client."""

import socket

try:
    from ustruct import pack
except ImportError:
    from struct import pack

from uosc.common import Bundle, Impulse, TimetagNow, to_frac


if isinstance('', bytes):
    have_bytes = False
    unicodetype = unicode  # noqa
else:
    have_bytes = True
    unicodetype = str

TYPE_MAP = {
    bytearray: 'b',
    bytes: 'b',
    float: 'f',
    int: 'i',
    False: 'F',
    Impulse: 'I',
    None: 'N',
    TimetagNow: 't',
    True: 'T',
    unicodetype: 's',
}


def pack_addr(addr):
    """Pack a (host, port) tuple into the format expected by socket methods."""
    pass


def pack_timetag(t):
    """Pack an OSC timetag into 64-bit binary blob."""
    pass


def pack_string(s, encoding='utf-8'):
    """Pack a string into a binary OSC string."""
    pass


def pack_blob(b, encoding='utf-8'):
    """Pack a bytes, bytearray or tuple/list of ints into a binary OSC blob."""
    pass


def pack_bundle(bundle):
    """Return bundle data packed into a binary string."""
    pass


def pack_midi(val):
    pass


def create_message(address, *args):
    """Create an OSC message with given address pattern and arguments.

    The OSC types are either inferred from the Python types of the arguments,
    or you can pass arguments as 2-item tuples with the OSC typetag as the
    first item and the argument value as the second. Python objects are mapped
    to OSC typetags as follows:

    * ``int``: i
    * ``float``: f
    * ``str``: s
    * ``bytes`` / ``bytearray``: b
    * ``None``: N
    * ``True``: T
    * ``False``: F
    * ``uosc.common.Impulse``: I
    * ``uosc.common.TimetagNow``: t

    If you want to encode a Python object to another OSC type, you have to pass
    a ``(typetag, data)`` tuple, where ``data`` must be of the appropriate type
    according to the following table:

    * c: ``str`` of length 1
    * h: ``int``
    * d: ``float``
    * I: ``None`` (unused)
    * m: ``tuple / list`` of 4 ``int``s or ``bytes / bytearray`` of length 4
    * r: same as 'm'
    * t: OSC timetag as as ``int / float`` seconds since the NTP epoch or the
        ``uosc.common.TimetagNow`` constant
    * S: ``str``

    """
    pass


class Client:
    def __init__(self, host, port=None):
        pass

    def send(self, msg, *args, **kw):
        pass

    def close(self):
        pass

    def __enter__(self):
        pass

    def __exit__(self, *args):
        pass


def send(dest, address, *args):
    pass
