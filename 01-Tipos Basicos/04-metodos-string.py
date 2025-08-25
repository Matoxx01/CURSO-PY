animal = "chaNChito feliz             "
poto = "z y motivado"
print(animal.upper())
print(animal.lower())
print(animal.capitalize())
print(animal.title())
print(animal.strip())
print(animal.lstrip())
print(animal.rstrip())
print(animal.find("cha")) #Indice
print(animal.find("Cha"))
print(animal.replace("cha", "PA").title())
print(animal.strip().replace("cha", "pa").replace("z", poto).title())
print("cha" in animal) #Boolean
print("cha" not in animal)