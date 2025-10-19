
"""
TP 1 — Calculatrice en Python (Première séance)
"""

# Fonctions de calcul de base 

import math

def addition(a: float, b: float) -> float:
    """Retourne la somme de a et b."""
    return a + b

def soustraction(a: float, b: float) -> float:
    """Retourne la différence a - b."""
    return a - b

def multiplication(a: float, b: float) -> float:
    """Retourne le produit a * b."""
    return a * b

def division(a: float, b: float) -> float:
    """Retourne le quotient a / b. Gère la division par zéro."""
    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible.")
    return a / b

# nouvelles fonctions 

def puissance(a: float, b: float) -> float:
    """Retourne a à la puissance b."""
    return a ** b

def modulo(a: float, b: float) -> float:
    """ Retourne le reste de la division a % b."""
    if b == 0:
        raise ZeroDivisionError("Modulo par zéro impossible.")
    return a % b

def racine_carree(a: float) -> float:
    """Retourne la racine carrée de a, avec vérification."""
    if a < 0: 
        raise ValueError("Racine carrée d'un nombre négatif est impossible à calculer.")
    return math.sqrt(a)

# Utilitaire: lecture robuste d'un nombre

def lire_nombre(message: str) -> float:
    """Demande un nombre à l'utilisateur jusqu'à obtenir une saisie valide."""
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            return float(texte)
        except ValueError:
            print("Saisie invalide. Entrez un nombre (ex: 3, 4.2, -7).")

# Affichage du menu

def afficher_menu() -> None:
    print("\n    Calculatrice - TP Python (Séance 1)   ")
    print("Choisissez une opération :")
    print("  1) Addition        (+)")
    print("  2) Soustraction    (-)")
    print("  3) Multiplication  (*)")
    print("  4) Division        (/)")
    print("  5) Puissance       (^)")
    print("  6) Modulo          (%)")
    print("  7) Racine carrée   (sqrt)")
    print("  s) Séries d'opérations")
    print("  h) Historique")
    print("  q) Quitter")

# Sélection de l'opération à partir du choix utilisateur

def obtenir_operation() -> str:
    """Retourne le symbole d'opération choisi: '+', '-', '*', '/', '^', '%', "sqrt",'s', 'h' ou 'q'."""
    choix = input("Votre choix: ").strip().lower()
    if choix in ("1", "+"):
        return "+"
    if choix in ("2", "-"):
        return "-"
    if choix in ("3", "*"):
        return "*"
    if choix in ("4", "/"):
        return "/"
    if choix in ("5", "^"):
        return "^"
    if choix in ("6", "%"):
        return "%"
    if choix in ("7", "sqrt"):
        return "sqrt"
    if choix in ("s", "séries"):
        return "s"
    if choix in ("h", "hist", "historique"):
        return "h"
    if choix in ("q", "quit", "exit"):
        return "q"
    print("Choix invalide. Réessayez.")
    return ""  # signaler un choix non valide


# Dictionnaire des opérations
operations = {"+": addition, "-": soustraction, "*": multiplication,
    "/": division,"^": puissance,"%": modulo,"sqrt": racine_carree}

def calculer(op, a, b=None):
    if op not in operations:
        raise ValueError(f"Opération inconnue: {op}")

    if op == "sqrt":   
        return operations[op](a)
    
    return operations[op](a, b)

def calculer_serie(historique: list[str]) -> None:
    print("\n    Mode Série d'Opérations    ")
    result = lire_nombre("Entrez le premier nombre: ")
    serie_str = str(result)  # expression initiale 

    while True:
        op = obtenir_operation()
        if op == "q":
            print("Fin de la série.")
            break
        if op == "h":
            print("Historique non disponible en série.")
            continue
        if op not in operations:
            print("Opération invalide.")
            continue

        try:
            rslt = result

            if op == "sqrt":
                result = calculer("sqrt", rslt)
                serie_str = f"sqrt({serie_str})"
                print("Résultat actuel:", result)
            else:
                # Binary operation: on demande le prochain nombre
                b = lire_nombre("Entrez le prochain nombre: ")
                result = calculer(op, rslt, b)
                serie_str = f"({serie_str}) {op} {b}"
                print("Résultat actuel:", result)

        except Exception as e:
            print("Erreur:", e)

        continuer = input("Continuer la série ? (o/n): ").strip().lower()
        if continuer not in ("o", "oui", "y", "yes", ""):
            print("Fin de la série. Résultat final:", result)
            # Ajouter dans l'historique sous forme correcte
            historique.append(f"Série: {serie_str} = {result}")
            break

def main() -> None:
    historique = []  
    # Boucle principale
    while True:
        afficher_menu()
        op = obtenir_operation()
        if op == "":
            continue
        if op == "q":
            print("Au revoir.")
            break
        if op == "s":
            calculer_serie(historique)
            continue
        if op == "h":
            if not historique:
                print("Aucun calcul effectue pour le moment.")
            else:
                print("\n Historique des calculs ")
                for lgn in historique:
                    print("{}", lgn)
            continue

        # Lecture des opérandes
        a = lire_nombre("Entrez le premier nombre: ")
        b = None
        if op != "sqrt":  
            b = lire_nombre("Entrez le second nombre: ")

# Choix du nombre de décimales
        while True:
            dec = input("Nombre de décimales (10 par default): ").strip()
            if dec == "":
                dec = 10
                break
            try:
                dec = int(dec)
                if dec < 0:
                    raise ValueError
                break
            except ValueError:
                print("Entrez un entier positif.")
        try:
            resultat = calculer(op, a, b)
            if op == "sqrt":
                print(f"Résultat: sqrt({a}) = {resultat:.{dec}f}")
                historique.append(f"sqrt({a}) = {resultat:.{dec}f}")
            else:
                print(f"Résultat: {a} {op} {b} = {resultat:.{dec}f}")
                historique.append(f"{a} {op} {b} = {resultat:.{dec}f}")
        except Exception as e:
            print(f"Erreur: {e}")
        # Option: demander si l'utilisateur veut continuer
        continuer = input("Continuer ? (o/n): ").strip().lower()
        if continuer not in ("o", "oui", "y", "yes", ""):
            print("Au revoir.")
            break

    # BONUS — Sauvegarde de l’historique à la fin
    if historique:
        with open("historique_calculs.txt", "w", encoding="utf-8") as f:
            for lgn in historique:
                f.write(lgn + "\n")
        print("\n Historique sauvegardé dans 'historique_calculs.txt'.")

# Tests rapides
assert addition(2,3) == 5
assert soustraction(18,23) == -5
assert multiplication(5,2) == 10
assert division(150,30) == 5
assert puissance(2,5) == 32
assert modulo(9,2) == 1
assert racine_carree(36) == 6

print("les tests sont verifiés.")
if __name__ == "__main__":
    main()
