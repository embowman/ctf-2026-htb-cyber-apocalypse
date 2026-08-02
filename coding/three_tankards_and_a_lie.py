nmq = input()
nmq = list(int(num) for num in nmq.split())
n = nmq[0]
m = nmq[1]
q = nmq[2]

tankards = list(i for i in range(n+1))

for _ in range(m):
    s = input().split()
    swap = (int(s[0]), int(s[1]))
    tankards[swap[0]], tankards[swap[1]] = tankards[swap[1]], tankards[swap[0]]

for _ in range(q):
    print(tankards.index(int(input())))
