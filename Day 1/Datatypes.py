#Given a = 7, b = 2, what type does a / b return vs a // b?
a, b = 7, 2
print(a / b, type(a / b))
print(a // b, type(a // b))

#Create a complex number z = 3 + 4j. Get its real part, imaginary part, and magnitude.
z = 3 + 4j
print(z.real, z.imag, abs(z))




#Is 0.1 + 0.2 == 0.3 in Python? Check it.
print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)



#Given s = "Data Science", slice out "Data" and "Science" separately.
s = "Data Science"
print(s[0:4])
print(s[5:12])



#Reverse "Kathmandu" using slicing only.
s2 = "Kathmandu"
print(s2[::-1])



#Check if "eSewa" exists inside "Payment via eSewa completed".
print("eSewa" in "Payment via eSewa completed")




#Convert "khalti wallet" to title case, then uppercase.
s3 = "khalti wallet"
print(s3.title())
print(s3.upper())


#What do bool(0), bool(""), bool([]), bool(None) return?
print(bool(0), bool(""), bool([]), bool(None))



#Given nums = [1, 2, 2, 3, 3, 3], count occurrences of 3.
nums = [1, 2, 2, 3, 3, 3]
print(nums.count(3))