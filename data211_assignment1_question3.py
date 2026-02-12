def returningDictionary(listOfStrings):
    stringsToInfoDictionary = {}
    for currentString in listOfStrings:
        stringLength = len(currentString)
        lengthParity = ""
        if stringLength % 2 == 0:
            lengthParity = "even"
        else:
            lengthParity = "odd"

        stringInfoDictionary = {"length": stringLength, "parity": lengthParity}
        stringsToInfoDictionary[currentString] = stringInfoDictionary
    return stringsToInfoDictionary
print(returningDictionary(["data","science"]))
#print in multiple lines