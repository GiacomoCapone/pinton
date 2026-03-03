with open("input.txt", "r") as f:
    contenuto = f.read()
    f.close()
    righe = contenuto.splitlines()
print("numero totale di righe:" {len(righe)})