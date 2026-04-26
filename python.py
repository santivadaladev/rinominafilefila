import os

# Cartella dove stanno i file
cartella = "C:/Users/TuoNome/Desktop/immagini"

# Prefisso nuovo nome
prefisso = "foto_"

# Contatore
contatore = 1

# Lista file
files = os.listdir(cartella)

for file in files:
    percorso_vecchio = os.path.join(cartella, file)

    # Controlla che sia un file
    if os.path.isfile(percorso_vecchio):
        estensione = file.split(".")[-1]

        nuovo_nome = f"{prefisso}{contatore}.{estensione}"
        percorso_nuovo = os.path.join(cartella, nuovo_nome)

        os.rename(percorso_vecchio, percorso_nuovo)

        contatore += 1

print("Boom 💥 file rinominati tutti")
