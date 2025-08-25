import os

os.system('cls')

# 1.

def convertToTuple(frase):
    frase1 = frase.lower()
    frase2 = frase1.replace(" ", "")
    frase3 = list(frase2)
    return frase3

# 2.

def countLetters(fraseList):
    dicCount = {}
    for letra in fraseList:
        if letra in dicCount:
            dicCount[letra] += 1
        else:
            dicCount[letra] = 1
    return dicCount

# 3.

def convertDictToListOfTuples(dicCount):
    listOfTuples = []
    for key, value in dicCount.items():
        listOfTuples.append((key, value))
    listOfTuples.sort()
    return listOfTuples

# 4.

def getMayorCount(listOfTuples):
    listOfValues = []
    list = []

    for key, value in listOfTuples:
        listOfValues.append(value)

    maxValue = max(listOfValues)

    for key, value in listOfTuples:
        if value == maxValue:
            list.append((key, value))
    return list

def giveFrase(listOfTuples2):
    maxValue = listOfTuples2[0][1]
    frase = f"""Los caracteres que mas se repiten con {maxValue} repeticiones son:\n"""
    for key, value in listOfTuples2:
        frase += f"- {key.upper()}\n"
    return frase

#-----------------------------------------------------------------------------#

frase = input("Introduce una frase: ")

print("""\nLa frase convertida a lista es:\n\n""", convertToTuple(frase))

#---------------------------------------------------------#

listCount = convertToTuple(frase)

print("""\nEl conteo de letras en un diccionario es:\n\n""", countLetters(listCount))

#---------------------------------------------------------#

tupleList = countLetters(listCount)

print("""\nLa lista de tuplas es:\n\n""", convertDictToListOfTuples(tupleList))

#---------------------------------------------------------#

mayorCount = convertDictToListOfTuples(tupleList)

print("""\nEl mayor conteo de letras es:\n\n""", getMayorCount(mayorCount))

#---------------------------------------------------------#

frase2 = getMayorCount(mayorCount)

print("""\nEl mayor conteo de letras es:\n\n""", giveFrase(frase2))