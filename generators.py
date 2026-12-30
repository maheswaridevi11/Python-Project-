booked={1,2,4}
free=(s for s in range(1, 11) if s not in booked)
print(next(free),next(free)) 
print(next(free),next(free))
print(next(free),next(free))
print(next(free))
print(next(free,"seats filled"))

# for i in range(1,11):
#     if i not in booked:
#         print(i)