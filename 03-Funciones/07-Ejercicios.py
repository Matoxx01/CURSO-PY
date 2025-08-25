# Como lo hice

def es_palindromo(texto):
    textomin = texto.lower()
    textoReal = textomin.replace(" ", "")
    reves = textoReal[::-1]
    if textoReal == reves:
        return True
    elif textoReal != reves:
        return False



print("Abba es :", es_palindromo("Abba"))
print("Reconocer es :", es_palindromo("Reconocer"))
print("Amo la paloma es :", es_palindromo("Amo la paloma"))
print("Hola Mundo es :", es_palindromo("Hola Mundo"))

# Como era

def no_space(texto):
    nuevo_texto = ""
    for char in texto:
        if char != " ":
            nuevo_texto += char
    return nuevo_texto

def reverse(texto):
    textoReves = ""
    for char in texto:
        textoReves += char + textoReves
    return textoReves

def esPalindromo(texto):
    texto = no_space(texto)
    reves = reverse(texto)


print("Abba es :", esPalindromo("Abba"))
print("Reconocer es :", esPalindromo("Reconocer"))
print("Amo la paloma es :", esPalindromo("Amo la paloma"))
print("Hola Mundo es :", esPalindromo("Hola Mundo"))