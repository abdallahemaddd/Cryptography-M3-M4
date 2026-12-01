p = 23
g = 5

a = 6
b = 15

A = pow(g, a, p)
B = pow(g, b, p)

alice_secret = pow(B, a, p)
bob_secret = pow(A, b, p)

print("Alice public key:", A)
print("Bob public key:", B)

print("Alice shared secret:", alice_secret)
print("Bob shared secret:", bob_secret)

print("Match:", alice_secret == bob_secret)