# def register_skill(skill, user_skills=[]):
#     user_skills.append(skill)
#     return user_skills

# # User 1 logs in
# print("Alice:", register_skill("Python"))
# # User 2 logs in (new user, no skills passed)
# print("Bob:", register_skill("GenAI"))

# def register_skill(skill, user_skills=None):
#     if user_skills is None:
#         user_skills = []

#     user_skills.append(skill)
#     return user_skills

# print("Alice:", register_skill("Python"))
# print("Bob:", register_skill("GenAI"))


def register_skill(skill,user_skills):
    user_skills.append(skill)
    return user_skills
skills=[]
print("Alice:", register_skill("python",list(skills)))
print("Bob:", register_skill("genAI",list(skills)))
print("Mahi:", register_skill("c++",list(skills)))