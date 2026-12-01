from src import error
from src import clear
from src.textfile import *
import time

def Decrypteur():
    while True :
        print("\n\nSouhaitez vous crypter un message que vous saisissez ou un fichier texte ?\n\n 1 - Saisir un message \n 2 - utiliser un .txt")
        saisi=input("\nOption sélectionné : ")
        if saisi == "1" :
            partxt = False
            clear.ClearCmd()
            messagecrypte = str(input("Saisir votre message Crypté : "))
            break
        elif saisi == "2" :
            partxt = True
            clear.ClearCmd()
            messagecrypte = ReadTxt()
            break
        else :
            print(error.err_choix_menu())
            time.sleep(3)
            clear.ClearCmd()
            continue
    if len(messagecrypte)<7:
        return error.err_message_trop_court()
    sommepourcle=0
    texteuncrypt=""
    caractere="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ ,;/!%éàèêîôöïë()[]=+-@&1234567890*$_<>|~'.?"
    caractereswap="Hride4xSB UyVg._IöTZbvp@Fé5D78nP~,=jJ6RNo!lè'm[K?tX+O*$|qGWaêzQMôEYsîL-ï%/<ë;3C2(9wA>1)]&àcukh0f"
    try:
        for i in range(0,5):
            sommepourcle+=int(messagecrypte[i])
    except ValueError:
        return error.err_cle_invalide()
    rouedecesar=caractereswap[sommepourcle:]+caractereswap[:sommepourcle]
    for y in range(6,len(messagecrypte)):
        for z in range(96):
            if messagecrypte[y]==rouedecesar[z]:
                texteuncrypt+=caractere[z]
                break
            else:
                if z==95:
                    texteuncrypt+=messagecrypte[y]
    if partxt == True :
        WriteTxt(texteuncrypt)
        return "\nRegarder dans l'emplacement du fichier de l'application. Normalement result.txt devrait s'y trouver."
    else :
        return "\n"+texteuncrypt