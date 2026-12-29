#store bike informatiom
bikes=[]

#function 1 add bike information
def add_bike():
    name = input("Enter the make of the bike: ")
    price = float(input("Enter the price: $"))
    model = input("Enter the model name: ")

    bike = {
        "name": name,
        "price": price,
        "model": model
    }
    # We use it to add the newly created bike dictionary to the expenses list.
    bikes.append(bike)
    print ("\n Bike Added successfully!!")







