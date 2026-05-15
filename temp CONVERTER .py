#Yubelis Martinez 
#Temp Converter
#Understanding how to format 
#I struggle with formatting 
#Basic if/elf and if/elif/else it helps with making decisions in programing 
#formating 
#how exact certin things have to be or else it will ruin task 
#I wish i understand the terminology more, i have an idea of whats going on.
#I do feel like I would benfit,more one one total explianton from the beging to get a
#foundational understand. Which is my goal. 





fTemp = float(input(" What is tempature"))
sScale= input(" Is is F or C")


if sScale == "F" or sScale == "f":
    if fTemp > 212:
        print(" temp cannot be grater then 212")
    elif fTemp <= 212:
        print(f'The Celsius Equivalent is: {(fTemp-32) * 5/9 :.1f}')
   
elif sScale == "C" or sScale == "c":
    if fTemp > 100:
        print(" temp cannot be grater then 100")
    elif fTemp <= 100:
        print(f'The Fahrentheit Equivalent is:{((9.0 / 5.0) * fTemp ) + 32:.1f}')
else:
    print(" You must enter F or C")
