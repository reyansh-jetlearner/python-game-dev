countries={"India": "New Delhi", "USA": "Washington DC","Egypt": "Cairo", "France": "Paris", "Japan": "Tokyo", "Germany": "Berlin", "Indonesia": "Jakarta", "Italy": "Rome", "Greece": "Atthens"}
def printcountry():
    for co,ca in countries.items():
        print("The capital of {co} is, {ca}".format(co=co, ca=ca))
printcountry()
newcountry=input("Enter a country name of your choice: ")
newcapital=input("Enter the capital of that country: ")
countries[newcountry]=newcapital
printcountry()

removecontry=input("Enter a country name you want to remove: ")
if removecontry in countries:
    del countries[removecontry]
    print("{removecontry} has been removed from the dictionary.".format(removecontry=removecontry))
else:
    print("{removecontry} is not found in the dictionary!".format(removecontry=removecontry))

def printcountry():
    for co,ca in countries.items():
        print("The capital of {co} is, {ca}".format(co=co, ca=ca))