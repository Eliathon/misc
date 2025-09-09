from pwnlib.util.fiddling import xor

ct = bytes.fromhex("0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104")
print(ct)

known = b"crypto{"
key_part = xor(ct[:len(known)], known)
key_byte = ct[-1] ^ ord("}")
key = key_part + bytes([key_byte])
print(key)


first_bytes = ct[:len(known)]
flag = xor(first_bytes, known)
print(flag)

flag1 = xor(ct, key * (len(ct)//len(key)))
print(flag1)
