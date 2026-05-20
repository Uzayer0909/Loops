string = input("Please enter your own String: ")

string2 = ('')

for i in string:
    string2 = i + string2


print("\nThe Original String", string)


print("the Reverse String = ", string2)



if (string == string2):
    print("Its a palindrome")
