
from pathlib import Path
from PIL import Image

dataset_path = Path(__file__).parent / "color"

images_corrompues = []

for classe in dataset_path.iterdir():

    if classe.is_dir():

        for fichier in classe.iterdir():

            if fichier.is_file():

                try:
                    with Image.open(fichier) as img:
                        img.load()

                except Exception:
                    images_corrompues.append(fichier)

#print("Nombre d'images corrompues :", len(images_corrompues))



import hashlib

hashes = {}
doublons = []

for classe in dataset_path.iterdir():

    if classe.is_dir():

        for fichier in classe.iterdir():

            if fichier.is_file():

                with open(fichier, "rb") as f:
                    contenu = f.read()

                empreinte = hashlib.md5(contenu).hexdigest()

                if empreinte in hashes:
                    doublons.append((fichier, hashes[empreinte]))

                else:
           
                   hashes[empreinte] = fichier

#print("Nombre de doublons :", len(doublons))

#print("\nListe des doublons :")

#for doublon, original in doublons:
   # print("Doublon :", doublon)
    #print("Original :", original)
    #print("-------------------")

from collections import Counter

formats = []

for classe in dataset_path.iterdir():

    if classe.is_dir():

        for fichier in classe.iterdir():

            if fichier.is_file():

                extension = fichier.suffix.lower()
                formats.append(extension)

compteur_formats = Counter(formats)

print("\nFormats des images :")

for format_image, nombre in compteur_formats.items():
    print(format_image, ":", nombre)

