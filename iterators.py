#--list--
orders = ["Biryani", "Dosa", "Pizza"]
n = iter(orders)
print("Cooking:", next(n))
for order in n:
    print("Waiting:", order)
#--tuple--
stations = ("Ameerpet", "Begumpet", "Miyapur")
s=iter(stations)
print("Next station:", next(s))
print("Next station:", next(s))
print("Next station:", next(s))
print(next(s,"Last stop"))

otp = "4829"
x=iter(otp)
a=int(next(x))
b=int(next(x))
c=int(next(x))
d=int(next(x))
print(a+b+c+d)

# --set--
coupons={"C101","C102","C103","C104","C105"}
n=iter(coupons)
print("Winner 1:", next(n))
print("Winner 2:", next(n))
for c in n:
    print("Better luck:", c)