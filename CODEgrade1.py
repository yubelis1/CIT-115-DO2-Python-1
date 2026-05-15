# Yubelis Martinez
# Grade Analyzer
#I like learning the format.
#I struggled with formatting. 
#I had help, but i learned how to do it.
#I learned how to write if and elif.
#I also learned a simple input validation 


#prompy user foor name
sName = input('What is your name')

#prompy user for 4 test scores

fTest1 = float(input("Test 1: "))
fTest2 = float(input("Test 1: "))
fTest3 = float(input("Test 1: "))
fTest4 = float(input("Test 1: "))

sDrop = input("Do you want to drop grade Y or N?")

#simple input validation

if fTest1 < 0 or fTest2 < 0 or fTest3 < 0 or fTest4 < 0:
    print( "Test scores must be grater than 0")
    exit()

if sDrop != "Y" and sDrop != "N":
    print("Please enter Y or N")
    exit()

if sDrop == "Y":
    if fTest1 <= fTest2 and fTest1 <= fTest3 and fTest1 <= fTest4:
        fAverage = (fTest2 + fTest2 + fTest3 + fTest4)/3

    elif fTest2 <= fTest1 and fTest2 <= fTest3 and fTest2 <= ftest4:
        fAverage = (fTest1 + fTest3 + fTest4)/3
            
    elif fTest2 <= fTest1 and fTest3 <= fTest2 and fTest3 <= ftest4:
        fAverage = (fTest1 + fTest2 + fTest4)/3

    else:
        fAverage = (fTest1 + fTest2 + fTest3)/3

else:
    fAverage = (fTest1 + ftest2 + fTest3 + fTest4)/4


if fAverage >= 97.0:
    sGrade = "A+"
elif fAverage > 94.0 and fAverage <= 96.9:
    sGrade = "A"
elif fAverage > 90.0 and fAverage <= 93.9: #change grades to match number
    sGrade = "A-"
elif fAverage > 87.0 and fAverage <= 89.9:
    sGrade = "B+"
elif fAverage > 84.0 and fAverage <= 86.9:
    sGrade = "B"
elif fAverage > 80.0 and fAverage <= 83.9:
    sGrade = "B-"
elif fAverage > 77.0 and fAverage <= 79.9:
    sGrade = "C+"
elif fAverage > 74.0 and fAverage <= 76.9:
    sGrade = "C"
    

print(f" {sName} your scores are {fAverage:.2f} and your grade is {sGrade}")
                
    
