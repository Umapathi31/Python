print("Welcome to python pizza deliveries")
size= input("what size pizza did u want? S or M or L")
pepperoni= (input("do u want pepperoni? (Y/N) "))
extra_cheese = (input("do u want extra cheese? (Y/N) "))
bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("please enter a valid size")
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else :
        bill += 3

if extra_cheese == "Y":

        bill += 1
print(f"your bill is {bill}")





