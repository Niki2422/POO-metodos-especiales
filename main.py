from clases.mago import Mago


merlin = Mago("Merlin",["Bola de fuego","Rayo"])
gandalf = Mago("Gandalf",["Llamar a las aguilas cuando termino la pelicula", "Bola de fuego"])

print(merlin) #devuelve metodo __str__ que habiamos generado
print(len(merlin)) #devuelve metodo __len__ que habiemos generado


print(gandalf)
print(len(gandalf))

copia_merlin = Mago("Merlin",["Bola de fuego","Rayo"])

print(merlin == copia_merlin)

mago_combinado = merlin + gandalf
print(mago_combinado)