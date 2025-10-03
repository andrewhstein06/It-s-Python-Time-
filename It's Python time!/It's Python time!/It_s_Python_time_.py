'''
Andrew Stein
4/26/2024
The purpose of this program is to calculate the factorial of a given number
'''
inputnum = input("Enter a positive integer: ")
isnum = inputnum.isnumeric()

if isnum == True:
        total= int(inputnum)
        while int(inputnum) != 1:
            total *= (int(inputnum) - 1)
            inputnum = int(inputnum) - 1
        print("Your number is: " + str(total))
else:
    print("error, please a positive integer")
 
'''
5 - 120
-2 - error
4.44 - error
gh - error
17 - 355687428096000
'''