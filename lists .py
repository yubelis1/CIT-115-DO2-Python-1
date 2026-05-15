# list and TUPLES

#LISTS ARE MUTABLE - means they can be changed or altered

#TUPLES ARE IMUTABLE - cannot change cannot be altered

numbers = [1,2,3,4,5]


##print(numbers)

##watchlist ={"Inception", "Matrix", "Interstellar"}

##print(watchlist)

#items = ["A", "B", "C"]

#for item in items:
         #print(items)

#customers = ["Alice", "BOB", "Charlie"]

#for name in customers:
         #print("Sending email to ", name)
#INEXIING
#print(items[1])


#size = len(customers)
#print(size)
         


items =["Widget", "Gadget", "sprocket"]
prices = [10.00, 20.00, 30.00]

print("Take 10% off all items")
#Iterating through the prices list by index
for i in range (len(prices)):
          discount = prices[i] * 0.10
          prices[i] = prices[i] - discount

          #use the index to print both the item name and the new price
          print(items[i], "new price:", prices[i])
