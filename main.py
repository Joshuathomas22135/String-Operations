# Store the values of your first name and last name in respective variables. Now add these two strings 
# and store them in the variable full name. Create another variable with the first name multiplied by 
# any number of your choice as its value. Print all the four variables Now add another variable to your 
# program with any string of your choice. Find its length, print its first and lastcharacter, 
# and print a sub-string of this original string as well.

firstName = str(input("Enter your first name: "))
lastName = str(input("Enter your last name: "))
repeatedText = "Ha"*10
text = "Powerful"

fullName = firstName + lastName

print(f"Full Name: {fullName}")
print(f"Text Multiplied 10 times: {repeatedText}")

print("Length of Word: ", len(text))
print("1st Letter of Word: ", text[0])
print("Last letter of Word: ", text[7])
print("Word sliced: ", text[0:5])