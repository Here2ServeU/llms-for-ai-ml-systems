"""A server that picks up and never speaks. Real sockets, all inside your own computer."""
import socket

TIMEOUT = 2  # seconds. None means: wait forever

you, silent_server = socket.socketpair()
you.settimeout(TIMEOUT)
print("asking ...")
try:
    you.recv(100)
except TimeoutError:
    print(f"no answer after {TIMEOUT} seconds, so I moved on")
