usuarios = [
    ["Chanchito", 4],
    ["Felipe", 1],
    ["Pulga", 5]
]

#  nombres = []
#
#  for usuario in usuarios:
#      nombres.append(usuario[0])
#  print(nombres)


# nombres = [expresion[0] for item in items]

# nombres = [usuario[0] for usuario in usuarios] # version corta (transformacion) -map-

# nombres = [usuario for usuario in usuarios if usuario[1] > 2] # version corta con condicion (filtrado) -filter-

# nombres = [usuario[0] for usuario in usuarios if usuario[1] > 2] # version corta con condicion (filtrado y transformado)


# descripcion = list(map(lambda: item: valorDeRetorno[numero de elemento de la lista], itemDeIteracion))

menosUsuarios = list(filter(lambda usuario: usuario[1] > 2, usuarios)) # version corta (filtrado) -filter-

nombres = list(map(lambda usuario: usuario[0], usuarios)) # version corta (transformacion) -map-

print(menosUsuarios)