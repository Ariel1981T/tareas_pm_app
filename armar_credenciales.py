

import json




contenido = {
    "installed": {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "redirect_uris": ["http://localhost"],
    }
}

if "PEGA-AQUI" in CLIENT_ID or "PEGA-AQUI" in CLIENT_SECRET:
    print("\nERROR: todavía tienes los placeholders sin reemplazar.")
    print("Abre este archivo, pega tu Client ID y Client Secret reales "
          "en las líneas marcadas, y vuelve a correr.\n")
    raise SystemExit(1)

with open("client_secret.json", "w") as f:
    json.dump(contenido, f, indent=2)

print("\nListo: se creó client_secret.json")
print(f"Client ID guardado: {CLIENT_ID}")
print("Ahora corre: python3 obtener_token.py\n")
