X = int(input())
Y = int(input())

def soma_divisores_proprios(n):
    total = 0
    i = 1
    while i < n:
        if n % i == 0:
            total = total + i
        i = i + 1
    return total

if soma_divisores_proprios(X) == Y and soma_divisores_proprios(Y) == X:
    print("amigos")
else:
    print("nao amigos")
