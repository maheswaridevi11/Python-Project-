#---int----to store whole numbers
red_pens=10
blue_pens=5
print("no of red pens=",red_pens)
print("no of blue pens=",blue_pens)
print("total:",red_pens + blue_pens)

#--float--Used to store decimal numbers
maths=99.50
science=95.82
social=89.00
total=maths + science + social
print("total marks=",total)

#--boolean--
def check_result(marks):
    is_pass = marks >= 35
    return is_pass
result = check_result(25)
print(result)

#--str--Storing names, addresses, messages, email IDs and passwords.
name = "Mahi"
city = "Hyderabad"
print("Name:", name)
print("City:", city)
print("Welcome to",city)

#--list--
songs = ["Song1", "Song2", "Song3"]
songs.append("Song4")
songs.remove("Song1")
print(songs)

#--Tuple--
days = ("Monday", "Tuesday", "Wednesday", "Thursday")

print("Days:", days)
print("First Day:", days[0])
print("Total Days:", len(days))
print("Count:", days.count("Monday"))
print("Index:", days.index("Wednesday"))

#--set--
booked_seats = {10, 15, 20}
booked_seats.add(25)
booked_seats.add(10)
print(booked_seats)

#--dict--
passenger={"name": "Mahi","age": 22,"seat_number": 15}
print(passenger["name"])
print(passenger["seat_number"])