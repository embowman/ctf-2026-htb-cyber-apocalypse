class Authorities:
    def __init__(self):
        self.clerks = list()
        self.countersigners = list()
        self.couriers = list()

        self.set_clerks()
        self.set_countersigners()
        self.set_couriers()

    def set_clerks(self):
        c = int(input())
        for _ in range(c):
            clerk = input()
            self.clerks.append(clerk)

    def set_countersigners(self):
        cs = int(input())
        for _ in range(cs):
            countersigner = input()
            self.countersigners.append(countersigner)

    def set_couriers(self):
        r = int(input())
        for _ in range(r):
            courier = input()
            self.couriers.append(courier)

    def process_orders(self):
        n = int(input())
        order_counter = 0
        for _ in range(n):
            c, cs, r = input().split()
            if c not in self.clerks:
                continue
            if cs not in self.countersigners:
                continue
            if r not in self.couriers:
                continue
            order_counter += 1
        print(order_counter)

a = Authorities()
a.process_orders()
