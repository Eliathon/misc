from pwnlib.util.fiddling import xor

k1 = bytes.fromhex("a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313")
k2_x_k1 = bytes.fromhex("37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e")
k2_x_k3 = bytes.fromhex("c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1")
flag_x_all = bytes.fromhex("04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf")
print(k1)
k2 = xor(k2_x_k1, k1)
print(k2)
k3 = xor(k2_x_k3, k2)
print(k3)
flag = xor(flag_x_all, k1, k2, k3)
print(flag)