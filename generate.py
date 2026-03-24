import random
alp = ['a', 'b']
for i in range(10):
    a = int(random.random() * 10)
    for j in range(a):
        print(alp[int(2*random.random())], end='')
    print()