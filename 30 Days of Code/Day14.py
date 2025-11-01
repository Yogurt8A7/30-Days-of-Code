class Difference:
    def __init__(self, a):
        self.__elements = a

    def computeDifference(self):
        abss = []
        for i in range(len(a)):
            for j in range(len(a)):
                abss.append(abs(a[i]-a[j]))
        self.maximumDifference = max(abss)

_ = input()
a = [int(e) for e in input().split(' ')]

d = Difference(a)
d.computeDifference()

print(d.maximumDifference)