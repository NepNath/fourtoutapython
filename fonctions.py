

def helloWorld(): # définition d'une fonction simple
    print("Hello World")

helloWorld() # appel de la fonction

def printSomething(string): # définition d'une fonction avec un paramètre
    print(string)

printSomething("toto") # "toto" dans la console

def addition(nombre1, nombre2):
    return nombre1 + nombre2 # return permet de retourner un résultat de la fonction, ou une variable.

print(addition(5, 10)) # affiche "15" dans la console

printSomething(addition(15, 10)) #  affiche "25" dans la console