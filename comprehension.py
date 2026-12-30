# # list ex...
# age = [24, 12, 37, 18]
# eligible = []
# for i in range(len(age)):
#     if age[i] > 18:
#         eligible.append(i)
# print("Eligible for vote:", eligible)
# # 
# age = [24, 12, 37, 18]
# eligible = [i for i in range(len(age)) if age[i] > 18]
# print("Eligible for vote", eligible)


# balances = [2000, 10000, 4500, 8000, 3000, 15000]
# low_balance = []
# for b in balances:
#     if b < 5000:
#         low_balance.append(b)
# print(low_balance)
# #comprehension
# balances = [2000, 10000, 4500, 8000, 3000, 15000]
# low_balance = [b for b in balances if b < 5000]
# print(low_balance)

# # set ex.....
# numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# unique={i for i in numbers}
# print(unique)

# number = [10, 15, 20, 25, 30, 35, 40, 45]
# con={n for n in number if n%5==0 and n>20}
# print(con)

# departments = ["CSE", "ECE", "CSE", "IT", "EEE", "IT"]
# unique_departments = {d for d in departments}
# print(unique_departments)


# #dict--
# employees = {
#     "Ravi": 20000,
#     "Priya": 30000,
#     "Mahi": 25000}
# annual_salary = {name: salary * 12 for name, salary in employees.items()}
# print(annual_salary)


n=dict(x for x in range(0,6+1,2))
print(type(n))