# import copy
 
# # Original list with a nested list inside it

# original = [1, 2, [3, 4]]
 
# # 1. Shallow Copy
# shallow = copy.copy(original)      # same as original.copy()
# shallow.append(99)                 # top-level change -> safe!
# shallow[2].append(5)               # nested change -> affects original!
# print("Original after shallow:", original)  # [1, 2, [3, 4, 5]]  (inner list changed!)
# print("Shallow:               ", shallow)   # [1, 2, [3, 4, 5], 99]
 
# # 2. Deep Copy
# deep = copy.deepcopy(original)
# deep[2].append(100)                # nested change -> safe!
#  print("Original after deep:   ", original)  # [1, 2, [3, 4, 5]]  (untouched!)
# print("Deep:                  ", deep)      # [1, 2, [3, 4, 5, 100]]


# Without lambda (verbose for a one-time rule)
def get_score(student):
    return student["score"]
 
sorted(students, key=get_score)
 
# With lambda (clean and idiomatic)
sorted(students, key=lambda s: s["score"])

def get_score(student):
    return student["score"]
sorted_students = sorted(students, key=get_score)
print(sorted_students)