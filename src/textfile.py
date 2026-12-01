import time
import src.clear as clear
from src.startprogram import ConfirmExit
import error

def ReadTxt():
    """
    Permet de récupérer le contenu d'un fichier txt
    """
    while True :
        namefile = input("Saisir le Nom de votre fichier .txt : ")
        veriftxt=""
        if len(namefile)>4:
            veriftxt+=namefile[len(namefile)-4:]
        if veriftxt!=".txt":
            namefile+=".txt"
        runfile = namefile
        try:
            file = open(runfile,"r",encoding="utf-8")
        except FileNotFoundError:
            clear.ClearCmd()
            print("\nNom de Fichier Non valide, veuillez vérifier votre saisi\n")
            while True:
                print("\n 1 - Re-saisir \n 0 - Quitter\n")
                ChoixOption=input("Option choisi : ")
                print("\n")
                if ChoixOption == "1" :
                    clear.ClearCmd()
                    break
                elif ChoixOption == "0":
                    clear.ClearCmd()
                    if ConfirmExit() == True:
                        break
                    else :
                        clear.ClearCmd()
                        continue
                else :
                    print(error.err_choix_menu())
                    time.sleep(3)
                    clear.ClearCmd()
                    continue
            continue
        break
    return file.read()

def WriteTxt(contenu):
    """
    Permet d'écrire un string dans un fichier txt
    """
    file = open("result.txt", "w", encoding="utf-8" )
    file.write(contenu)