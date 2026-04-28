import sys

DEBUG = WARNING = INFO = ERROR = CRITICAL = None


class Logger:
    def __init__(self, name):
        pass

    def log(self, level=DEBUG, msg="", *args):
        pass

    def debug(self, msg, *args):
        pass

    exception = critical = error = warning = info = debug


log = Logger("uosc.fakelogger")


def basicConfig(*args, **kwargs):
    pass


def getLogger(name):
    pass
