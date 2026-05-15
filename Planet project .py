#Yubelis Martinez
# Panetary Weights Project
# I like understanding what im doing and doing this project help me understand pyton a little better.
# I struggle with understanding when i should use uppercase and lowercase
#1.I first declared the planet weight
#2.Then I input what I wanting the out come to be.
#3.Then I had pyton calculate the weights 


#Declaring Planetry Weights 
FMERCURY = 0.38
FVENUS = 0.91
FMOON = 0.165
FMARS = 0.38
FJUPITER = 2.34
FURANUS =0.92
FSATURN = 0.93
FNEPTUNE =1.12
FPLUTO = 0.66

#Input - Name and Weight

SName = input("What is your name?")

fWeight = float(input ("What is your weight "))

#Processing - Claculations for user weights

fMercury_WeightsYM  = FMERCURY * fWeight
fVenus_WeightYM = FVENUS * fWeight
fMoon_WeightYM = FMOON * fWeight
fMars_WeightYM = FMARS * fWeight
fJupiter_WeightYM = FJUPITER* fWeight
fUranus_WeighYMt = FURANUS * fWeight
fSaturn_WeightYM = FSATURN * fWeight
fNeptune_WeightYM = FNEPTUNE * fWeight
fPluto_WeightYM  = FPLUTO  * fWeight

#output print out all of the weights and stuff 
print(f"{SName}, Here are your Solar weights") 

print(f'{"Weights on Mercury:":<25} {fMercury_Weights:>10.2f}')
print(f'{"Weights on Venus :":<25} {fVenus_Weight:>10.2f}')
print(f'{"Weights on Moon:":<25} {fMoon_Weight:>10.2f}')
print(f'{"Weights on Mars:":<25} {fMars_Weight:>10.2f}')
print(f'{"Weights on Jupiter:":<25} {fJupiter_Weight:>10.2f}')
print(f'{"Weights on Uranus:":<25} {fUranus_Weight:>10.2f}')
print(f'{"Weights on Saturn:":<25} {fSaturn_Weight:>10.2f}')
print(f'{"Weights on Neptune:":<25} {fNeptune_Weight:>10.2f}')
print(f'{"Weights on Pluto:":<25} {fPluto_Weight:>10.2f}')
