# 🔐 Micro-CryptDecrypt

**Micro-CryptDecrypt** est un petit logiciel Python en ligne de commande permettant de chiffrer (crypter) et déchiffrer des messages texte à l'aide d'une clé de cryptage.

---

## ✨ Fonctionnalités

* 🔒 **Chiffrement de texte :** Saisissez votre phrase et obtenez en une version crypté unique grâce a la clé de cryptage.
* 🔓 **Déchiffrement rapide :** Obtenez le message original en insérant le message crypté.
* 📄 **Import depuis un fichier `.txt` :** Chargez directement un message depuis n'importe quel fichier texte placé à côté du logiciel.
* 💾 **Export dans `Result.txt` :** Sauvegardez automatiquement le résultat chiffré ou déchiffré dans un fichier `Result.txt`.

---

## 🚀 Téléchargement et Utilisation (Windows - Recommandé)

Aucune installation de Python n'est requise pour utiliser le logiciel sur Windows.

1. Rendez-vous dans l'onglet **[Releases](https://github.com/MathieuJULIEN/Micro-CryptDecrypt/releases)** sur la droite de cette page.
2. Téléchargez le fichier `Micro-CryptDecrypt.exe` de la dernière version disponible.
3. Double-cliquez sur le fichier pour lancer le programme.

> **⚠️ Note concernant Windows SmartScreen :** Comme le logiciel n'a pas la signature numérique par un certificat payant, Windows peut afficher un écran bleu *"Windows a protégé votre ordinateur"*. Cliquez simplement sur **Informations complémentaires** et **Exécuter quand même**.

---

## 📄 Utilisation avec des fichiers `.txt`

Pour chiffrer ou déchiffrer un fichier texte directement :

1. Placez votre fichier `.txt` dans le **même dossier** que `Micro-CryptDecrypt.exe` (ou `main.py` si vous lancez le code source). Un fichier `example.txt` est disponible dans le dépôt pour tester.
2. Lancez le programme et choisissez l'option de lecture depuis un fichier.
3. Saisissez le **nom de votre fichier** (ex. `example.txt`) lorsque le logiciel vous le demande.
4. Récupérez le résultat généré automatiquement dans le fichier **`Result.txt`** créé dans ce même dossier.

---

## 🛠️ Lancer depuis le code source (Windows, Mac, Linux, Mobile)

Si vous souhaitez exécuter le code Python directement ou explorer les fichiers dans `src/` :

1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com/MathieuJULIEN/Micro-CryptDecrypt
   ```

2. **Lancer le programme :**
   ```bash
   python main.py
   ```

---

## 🗺️ Évolutions prévues (Roadmap)

* [x] Création de l'exécutable Windows (`.exe`) avec icône personnalisée (`Micro-CryptDecrypt.ico`) **(v1.0)**.
* [x] Vérification d'une potentielle mise à jour pour l'exécutable **(v1.1)**.
* [x] Lecture d'un message depuis un fichier `.txt` **(v2.0)**.
* [x] Envoi du résultat chiffré ou déchiffré dans un fichier `Result.txt` **(v2.0)**.
* [ ] Création d'une Interface graphique pour ne plus exécuter dans le terminal. **(v2.1)**
* [ ] Version web accessible directement sur téléphone. **(v2.1)**

---

## 📜 Licence

Ce projet est distribué sous licence **MIT** — voir le fichier [LICENSE](LICENSE) pour plus de détails.

---
*Développé par [MathieuJULIEN](https://github.com/MathieuJULIEN)*
