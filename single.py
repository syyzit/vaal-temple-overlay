"""Start once, on a port nobody else is using."""
import http.client


def only_one(name):
    """A name Windows keeps while the program runs. None means another copy already holds it."""
    import win32api, win32event
    lock = win32event.CreateMutex(None, False, name)
    return None if win32api.GetLastError() == 183 else lock


def is_overlay(port):
    """Is it this overlay on the port (an older copy or the original), or some other program?"""
    link = http.client.HTTPConnection('127.0.0.1', port, timeout=2)
    try:
        link.request('GET', '/__bridge.js')
        return b'/__report' in link.getresponse().read()
    except (OSError, http.client.HTTPException):
        return False
    finally:
        link.close()


def serve(first, start):
    """start(port) on the first free port from `first` on, or on any free one. None if an overlay is already there."""
    for port in (*range(first, first + 10), 0):
        try:
            return start(port)
        except OSError:
            if port and is_overlay(port):
                return None
