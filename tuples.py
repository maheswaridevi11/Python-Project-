#oredered
#allows duplicates
#immutable


a=(1,2,3,4,5,6,1)
print(type(a))
print(a[5])
print(a[0:3])

#methods
print(a.count(1))
print(a.index(1))

a=([1,2,3],4,5)
a[0].append(4)
print(a)