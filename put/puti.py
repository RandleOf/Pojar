import matplotlib.pyplot as plt
import numpy as np
from deff import finish, mat, koord, kletka, minsind, isparenie


start_pos = np.array([0, 50])
final_pos = np.array([50, 0])
xmax = 100
ymax = 100
l = 1
m = 10

vseputi = []
pos = koord(xmax, ymax)
lok = mat(xmax, ymax, 0)
fer = mat(xmax, ymax, 0.2)

vsepyti = []
vsedlini = []
for iteration in range(20):
    dlinam = []
    posm = start_pos
    position = []
    for j in range(50):
        dlina = 0
        posmas = []
        posm = start_pos
        while finish(posm, final_pos):
            posmas.append(posm)
            posm = kletka(fer, posm, final_pos, l, m, lok, xmax, ymax)
            dlina += 1
            print(posm)
        dlinam.append(dlina)
        position.append(posmas)
        print('муравей готов')
    vsedlini.append(min(dlinam))
    vsepyti.append(position[minsind(dlinam)])
    fer = isparenie(fer, xmax, ymax)
    for path in position:
        for koord in path:  # ИСПРАВЛЕНИЕ: исправили обращение к координатам
            x = koord[0]
            y = koord[1]
            fer[x, y] += 1/max(dlinam)
    print('итерация готова')

lightmax = min(vsedlini)
rrr = minsind(vsedlini)

pyt = vsepyti[rrr]

pyt2 = []
for i in range(len(pyt)):
    koordd = pyt[i]
    pyt2.append([int(koordd[0]), int(koordd[1])])

x = []
y = []

for i in range(len(pyt)):
    koordd = pyt2[i]
    x0 = koordd[0]
    y0 = koordd[1]
    x.append(x0)
    y.append(y0)
    
plt.xlim(-1 , 100)
plt.ylim(-1 , 100)
plt.grid()
plt.plot(x, y)
plt.show()

plt.gca().set_aspect('equal')
