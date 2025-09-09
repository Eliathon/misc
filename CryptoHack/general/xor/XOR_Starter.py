from pwnlib.util.fiddling import xor

l = ord("l")
a = ord("a")
b = ord("b")
e = ord("e")
l2 = ord("l")

print(xor(13, l))
print(xor(13, a))
print(xor(13, b))
print(xor(13, e))
print(xor(13, l2))