#1. Basic variables + f-string
name = "Rajal"
age = 22
gpa = 3.7
print(f"My name is {name}, I am {age} years old, and my GPA is {gpa}.")



#2. Swap two variables without a third
a, b = 5, 10
a, b = b, a
print("Swapped:", a, b)



#3. Assignment (=) vs comparison (==)
x = 5  
print(x == 5)


#4. Division operators
x, y = 10, 3
print(x / y)   
print(x // y) 
print(x % y)



#5. String input -> int conversion
num1 = 10
num2 = 12

result = int(num1) + int(num2)
print(result)



#6. type() checks
a, b, c, d = 5, 5.0, "5", True
print(type(a))  
print(type(b))  
print(type(c))  
print(type(d))  


#7. String -> float -> int conversion
s = "3.14"
f = float(s)   
i = int(f)     
print(f, i)



#8. Modifying a global variable inside a function
counter = 0

def increment():
    global counter  
    counter += 1
 
increment()
print(counter) 



#9. Local vs global scope
x = 10
def foo():
    x = 20          
    print(x)        
foo()
print(x)  



#10. Multiple assignment / unpacking
a, b, c = 1, 2, 3
print(a, b, c)
 
nums = [10, 20, 30]
x, y, z = nums
print(x, y, z)





#11. Unpacking with 
nums = [1, 2, 3, 4, 5]
first, *middle, last = nums
print(first, middle, last) 


#12. Mutability gotcha — lists
a = [1, 2, 3]
b = a            
b.append(4)
print(a)   



#Fix: make a real copy
a = [1, 2, 3]
b = a.copy()   
b.append(4)
print(a) 


#13. Mutability — ints are immutable, unlike lists
a = 5
b = a
b += 1
print(a, b) 





#14. Fraud detection style variables
amount = 15000.00
sender_wallet = "eSewa_9812345678"
receiver_wallet = "Khalti_9800011122"
is_flagged = True
 
print(f"Txn: Rs.{amount} | {sender_wallet} -> {receiver_wallet} | Flagged: {is_flagged}")




#15. Balance deduction
balance = 5000.75
transaction = 1250.50
balance -= transaction
print(f"New balance: Rs.{round(balance, 2)}")


#16. Running total over a loop
transactions = [100, -50, 200, -75]
running_total = 0
for t in transactions:
    running_total += t
    print(f"Transaction: {t:+d} | Running total: {running_total}")