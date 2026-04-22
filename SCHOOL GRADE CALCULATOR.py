print("Enter student's name: ")
name = input()
print("Enter " + name.upper() + " grades for the five subjects: ")
SUM_OF_ALL_SUBJECTS = 500
percentage = 100
subjects1 = int(input("subject 1: "))
subjects2 = int(input("subject 2: "))
subjects3 = int(input("subject 3: "))
subjects4 = int(input("subject 4: "))
subjects5 = int(input("subject 5: "))
Total_1 = (subjects1 + subjects2 + subjects3 + subjects4 + subjects5)
print("Your total score is: " + str(Total_1))
Total_2 = int(Total_1 / SUM_OF_ALL_SUBJECTS * percentage)
print("Your percentage score is: " + str(Total_2))
#print(Total_2)
print("You scored " + str(Total_2))
if Total_2 > percentage:
    print("error".upper())
elif Total_2 == percentage:
    print("You got A+ That's Excellent, keep up the good work ")
    print("Thank you".upper())
elif Total_2 >= 80:
    print("You got A- You did a very goood job ")
    print("Thank you".upper())
elif Total_2 >= 70:
    print("You got B+ Marvellous effort keep it up ")
    print("Thank you".upper())
elif Total_2 >= 60:
    print("You got B- Maintain or go higher next time ")
    print("Thank you".upper())
elif Total_2 >= 50:
    print("You got C+ There's more room for improvement ")
    print("Thank you".upper())
elif Total_2 >= 40:
    print("You got C- You need to work harder next time ")
    print("Thank you".upper())
elif Total_2 >= 30:
    print("You got D That's not a good result work on yourself ")
    print("Thank you".upper())
elif Total_2 >= 20:
        print("You got E That's not a good result work on yourself")
        print("Thank you".upper())
elif Total_2 < 20:
        print("You got F That's not a good result work on yourself ")
        print("Thank you".upper())


