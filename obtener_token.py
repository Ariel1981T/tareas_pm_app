

import os
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/tasks.readonly"]
ARCHIVO_CREDENCIALES = "client_secret.json"

if __name__ == "__main__":
    if not os.path.exists(ARCHIVO_CREDENCIALES):
        print(f"\nERROR: no encuentro '{ARCHIVO_CREDENCIALES}' en esta carpeta.")
        print("Descárgalo desde Google Cloud Console → APIs y servicios → "
              "Credenciales → clic en el ícono de descarga junto a tu ID de "
              "cliente de OAuth → guárdalo aquí con ese nombre exacto.\n")
        raise SystemExit(1)

    flow = InstalledAppFlow.from_client_secrets_file(ARCHIVO_CREDENCIALES, SCOPES)

  
    import json
    with open(ARCHIVO_CREDENCIALES) as f:
        datos_verif = json.load(f)
        info_verif = datos_verif.get("installed") or datos_verif.get("web")
    print(f"\nUsando client_id: {info_verif['client_id']}")
    print("Verifica que coincida EXACTO con el que ves en Google Cloud Console.\n")
    input("Presiona Enter para continuar y abrir el navegador...")

    creds = flow.run_local_server(port=0)

    
    import json
    with open(ARCHIVO_CREDENCIALES) as f:
        datos = json.load(f)
    info = datos.get("installed") or datos.get("web")

    print("\n" + "=" * 60)
    print("¡Listo! Copia estos 3 valores a secrets.toml (sección [google_oauth]):")
    print("=" * 60)
    print(f'client_id     = "{info["client_id"]}"')
    print(f'client_secret = "{info["client_secret"]}"')
    print(f'refresh_token = "{creds.refresh_token}"')
    print("=" * 60)
    print("El refresh_token no caduca mientras no revoques el acceso, "
          "así que este paso NO hay que repetirlo.")
