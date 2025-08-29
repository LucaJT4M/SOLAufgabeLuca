from cryptography.fernet import Fernet

# 1. Schlüssel generieren (dieser muss sicher gespeichert werden!)
key = Fernet.generate_key()
cipher = Fernet(key)

print("Geheimer Schlüssel:", key.decode())

# 2. Nachricht verschlüsseln
nachricht = "Mein Passwort ist superGeheim123!".encode()
verschluesselt = cipher.encrypt(nachricht)
print("Verschlüsselt:", verschluesselt.decode())

# 3. Nachricht wieder entschlüsseln
entschluesselt = cipher.decrypt(verschluesselt)
print("Entschlüsselt:", entschluesselt.decode())