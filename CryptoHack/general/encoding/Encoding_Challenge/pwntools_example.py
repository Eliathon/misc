import base64
import codecs

from Crypto.Util.number import long_to_bytes
from pwn import * # pip install pwntools
import json

r = remote('socket.cryptohack.org', 13377, level = 'debug')

def json_recv():
    line = r.recvline()
    return json.loads(line.decode())

def json_send(hsh):
    request = json.dumps(hsh).encode()
    r.sendline(request)

i = 0
while i < 101:
    received = json_recv()

    print("Received type: ")
    print(received["type"])
    print("Received encoded value: ")
    print(received["encoded"])

    if received["type"] == "base64":
        to_send = {
            "decoded": base64.b64decode(received["encoded"]).decode()
        }
        json_send(to_send)

    elif received["type"] == "hex":
        to_send = {
            "decoded": bytes.fromhex(received["encoded"]).decode()
        }
        json_send(to_send)

    elif received["type"] == "rot13":
        to_send = {
            "decoded": codecs.decode(received["encoded"], "rot_13")
        }
        json_send(to_send)

    elif received["type"] == "bigint":
        n = int(received["encoded"], 16)
        to_send = {
            "decoded": long_to_bytes(n).decode()
        }
        json_send(to_send)

    elif received["type"] == "utf-8":
        to_send = {
             "decoded": "".join(chr(b) for b in received["encoded"]),
        }
        json_send(to_send)

    print("Sending decoded value: ")
    print(to_send["decoded"])

    print("i:")
    print(i)

    i = i + 1