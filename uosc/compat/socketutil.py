# -*- coding: utf-8 -*-
#
#  uosc/socketutil.py
#

import socket


INET_ADDRSTRLEN = 16
INET6_ADDRSTRLEN = 46

inet_ntoa = getattr(socket, 'inet_ntoa', None)
if not inet_ntoa:
    import ffilib
    inet_ntoa = ffilib.libc().func("s", "inet_ntoa", "p")


inet_ntop = getattr(socket, 'inet_ntop', None)
if not inet_ntop:
    import ffilib
    _inet_ntop = ffilib.libc().func("s", "inet_ntop", "iPpi")

    def inet_ntop(af, addr):
        pass


def get_hostport(addr):
    pass
