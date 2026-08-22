#Check if a given number is positive, negative, or zero.
num = -5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")



#Check if a number is even or odd.
num = 7
if num % 2 == 0:
    print("Even")
else:
    print("Odd")



#Given a transaction amount, print "Flagged" if it's above 10000, otherwise.
amount = 12000
if amount > 10000:
    print("Flagged")
else:
    print("Approved")




#Given a person's age, print "Eligible to vote" if 18 or above, else "Not eligible".
age = 20
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")




#Given three numbers, find and print the largest one using if-elif-else.
a, b, c = 10, 25, 17
if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)





#Check if a wallet type is "eSewa", "Khalti", or "Fonepay" and print a message specific to each; print "Unknown wallet" for anything else.
wallet = "Khalti"
if wallet == "eSewa":
    print("eSewa wallet detected")
elif wallet == "Khalti":
    print("Khalti wallet detected")
elif wallet == "Fonepay":
    print("Fonepay wallet detected")
else:
    print("Unknown wallet")


#Given a student's marks, assign a grade: >=90 → A, >=75 → B, >=50 → C, else Fail.
marks = 82
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail") 



#Check if a given year is a leap year.
year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")



#Given a transaction amount and sender_wallet, flag it if amount > 15000 AND sender_wallet == "eSewa".
amount = 18000
sender_wallet = "eSewa"
is_flagged = False
if amount > 15000 and sender_wallet == "eSewa":
    is_flagged = True
print(is_flagged)