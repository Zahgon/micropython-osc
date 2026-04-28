# -*- coding: utf-8 -*-
#
#  uosc/server.py
#
"""A minimal OSC UDP server."""

try:
    from ustruct import unpack
except ImportError:
    from struct import unpack

try:
    import logging
except ImportError:
    import uosc.compat.fakelogging as logging

from uosc.common import Impulse, TimetagNow, to_time


log = logging.getLogger("uosc.server")


def split_oscstr(msg, offset):
    pass


def split_oscblob(msg, offset):
    pass


def parse_timetag(msg, offset):
    """Parse an OSC timetag from msg at offset."""
    pass


def parse_message(msg, strict=False):
    pass


def parse_bundle(bundle, strict=False):
    """Parse a binary OSC bundle.

    Returns a generator which walks over all contained messages and bundles
    recursively, depth-first. Each item yielded is a (timetag, message) tuple.

    """
    pass


def handle_osc(data, src, dispatch=None, strict=False):
    pass
