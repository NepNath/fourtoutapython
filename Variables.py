"""
                                                            Types :
                En Python, les variables ne sont pas obligatoirement typées, mais peuvent tout de même l'être
                        (pour une question de clartée de code ou de fonctionnement sur des gros projets)
"""



# ---------------- les nombres ---------------- :
nombre: int = 5

decimal: float = 3.14

# ---------------- les textes ---------------- :

texte: str = "ceci est un texte, appelé 'string' "

# à noter qu'il y a plusieurs manières de déclarer des string, il y a :
#       les doubles quotes -> ",
#       les simples quotes -> ",
#       les triples quotes -> """ ou ''' (permet de faire des strings sur plusieurs lignes),
#       les f-strings -> f"" (permet d'insérer des variables dans une string avec des accolade)

# ---------------- le booléen ---------------- :

booleen: bool = True

# ---------------- les collections ---------------- :
"""
Les collections sont des variables pouvant stocker plusieurs valeurs, elles sont très utiles pour stocker des données et les manipuler.
Les données sont acceccibles via un "index" commençant de 0 à x.
Par exemple, dans ma liste "numbers = [1, 2 ,3 ]", mon 1 est à l'index 0, et mon 3 est à l'index 2.

Pour y accéder, je peux faire l'expression suivante : numbers[1] ce qui me donnera 2.
Tout les types de variables peuvent être utilisé dans les collections, il est donc possible de faire des listes de listes (ce qui est rapidement bordélique)
"""

listes: list[int] = [1, 2, 3, 4, 5] #liste modifiable

tuples: tuple[str, str, str,] = ("un", "deux", "trois") #liste non modifiable

sets: set[float] = {1.248, 2.48, 2.48, 3.115, 4.695, 5.152} #liste à élément unique, si des doublons existes, ils seront supprimé

dictionnaires: dict = {
    "prénom" : "Nathan",
    "Age": 21,
    "Ville" : "Bordeaux"
}

"""
pour montrer les types de variables, je les ai toute définie, ce qui est pas obligatoire en python tout comme dans d'autre langages (comme le javascript)
or, certains language ont besoin d'avoir un type de précisé.

En python, une déclaration simple de variable ressemble à ça : 
"""

nombre_simple = 15
une_decimale_simple = 34.5

un_texte_simple = "bonjour"

un_booleen_simple = False

une_simple_liste = [1, 2, 3, 4, 5]
