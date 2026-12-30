# def booking(func):
#     def inner():
#         print("you selected a seat")
#         func()
#         print("enjoy your movie")
#     return inner
# @booking
# def pay_ticket():
#     print("you paid for the ticket")
# pay_ticket()


def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Addition started")
        func(*args, **kwargs)
        print("Addition completed")
    return wrapper
@my_decorator
def add(a, b):
    print("Sum:",args)
add(10,5,1,25,20)