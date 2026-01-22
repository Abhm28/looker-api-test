import looker_sdk
import os
import json
from looker_sdk.sdk.api40 import models as ml

# Environment configuration
os.environ["LOOKERSDK_BASE_URL"] = "<hostname />"
os.environ["LOOKERSDK_API_VERSION"] = "4.0"
os.environ["LOOKERSDK_CLIENT_ID"] = "Client_id"
os.environ["LOOKERSDK_CLIENT_SECRET"] = "Secret"

try:
    sdk = looker_sdk.init40()
    print("Connection with Looker SDK established")
except Exception as e:
    print(f"Authentication error: {e}")
    exit()

print("-" * 50)

try:
    # 1. Crear el perfil básico del usuario
    new_user = sdk.create_user(
        body=ml.WriteUser(
            first_name="Abraham",
            last_name="Vega"
        )
    )
    user_id = new_user.id
    print(f"Usuario creado con ID: {user_id}")

    # 2. Agregar el email de acceso (CredentialsEmail)
    sdk.create_user_credentials_email(
        user_id=user_id,
        body=ml.WriteCredentialsEmail(
            email="testevega@gmail.com"
        )
    )
    print(f"Email {new_user.email} vinculado exitosamente.")

except Exception as e:
    print(f"Error durante el proceso: {e}")
