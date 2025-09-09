from pwnlib.util.fiddling import xor

k1 = bytes.fromhex("73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d")
print(k1)

i = 0
while i < 128:
    flag = xor(k1, i)
    i = i + 1
    print(i)
    print(flag)