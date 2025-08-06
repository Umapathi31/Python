#fruits = ["apple", "banana", "cherry"]
#for fruit in fruits:
  #  print(fruit)

#student_score = [100,20,300,40,50,20]

#max_score = 0
#for score in student_score:
 #   if score > max_score:
  #      max_score = score
#print(max_score)

#total_score =  sum(student_score)
#sum = 0
#for score in student_score:
 #   sum += score
#print(sum)

#total = 0
#for number in range(1, 101):
 #   total +=number
#print (total)

for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("fizzbuzz")
    elif number % 3 == 0:
        print("fizz")
    elif number % 5 == 0:
        print("buzz")
    else:
        print(number)

