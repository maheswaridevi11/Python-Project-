# def pos_neg_zero(num):
#     if num>0:
#         print("Positive")
#     elif num<0:
#         print("Negative")
#     else:
#         print("Zero")
# n=int(input())
# pos_neg_zero(num)

# def largest_of_two(a,b):
#     if a>b:
#         print(a)
#     else:
#         print(b)
# a=int(input())
# b=int(input())
# largest_of_two(a,b)
 
# def divisible(num):
#     if num%5==0 and num%11==0:
#         print("divisible by both")
#     else:
#         print("not divisible by both")
# num=int(input())
# divisible(num)

# def leapyear(num):
#     if num%400==0:
#         print("leap year")
#     elif num%4==0 and num%100!=0:
#         print("leap year")
#     else:
#         print("not a leap year")
# num=int(input())
# leapyear(num)

# def largest_three(a,b,c):
#     if a>b and a>c:
#         print(a,"is greater")
#     elif b>a and b>c:
#         print(b,"is greater")
#     else:
#         print(c,"is greater")
# a=int(input())
# b=int(input())
# c=int(input())
# largest_three(a,b,c)
 
# def count(num):
#     c=0
#     while num!=0:
#         r=num%10
#         c+=1
#         num=num//10
#     print(c)
# num=int(input())
# count(num)

# def sum(num):
#     s=0
#     while num!=0:
#         r=num%10
#         s=s+r
#         num=num//10
#     print(s)
# num=int(input())
# sum(num)

# def reverse(num):
#     rev=0
#     while num!=0:
#         r=num%10
#         rev=rev*10+r
#         num=num//10
#     print(rev)
# num=int(input())
# reverse(num)

# def palindrome(num):
#     rev=0
#     t=num
#     while t!=0:
#         r=t%10
#         rev=rev*10+r
#         t=t//10
#     if rev==num:
#         print(num,"is palindrome")
#     else:
#         print(num,"is not a palindrome")
# num=int(input())
# palindrome(num)

# def even_odd_digits(num):
#     e=o=c=0
#     while num!=0:
#         r=num%10
#         if r%2==0:
#             e+=1
#         else:
#             o+=1
#         num//=10
#     print("even =",e)
#     print("odd =",o)
# num=int(input())
# even_odd_digits(num)

# def factorial(num):
#     fact=1
#     while num!=0:
#         fact=num*fact
#         num-=1
#     print(fact)
# num=int(input())
# factorial(num)

# def multiplication(num):
#     i=1
#     while i<=10:
#         r=num*i
#         i+=1
#         print(r)
# num=int(input())
# multiplication(num)

# def even_digits(num):
#     e=0
#     while num!=0:
#         r=num%10
#         if r%2==0:
#             e+=1
#         num//=10
#     print(e)
# num=int(input())
# even_digits(num)

# def odd_digits(num):
#     o=0
#     while num!=0:
#         r=num%10
#         if r%2!=0:
#             o+=1
#         num//=10
#     print(o)
# num=int(input())
# odd_digits(num)

# def zero_count(num):
#     c=0
#     while num!=0:
#         r=num%10
#         if r==0:
#             c+=1
#         num//=10
#     print(c)
# num=int(input())
# zero_count(num)

# def product(num):
#     p=1
#     if num==0:
#         print(0)
#     else:
#         while num!=0:
#             r=num%10
#             p=p*r
#             num//=10
#         print(p)
# num=int(input())
# product(num)

