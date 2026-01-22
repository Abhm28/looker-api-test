import looker_sdk # Note that the pip install required a hyphen but the import is an underscore.
import os
import json

from looker_sdk.sdk.api40 import models as ml
from looker_sdk.rtl import transport

from typing import Sequence, Optional

os.environ["LOOKERSDK_BASE_URL"] = "hostname"
os.environ["LOOKERSDK_API_VERSION"] = "4.0"
os.environ["LOOKERSDK_VERIFY_SSL"] = "true"
os.environ["LOOKERSDK_TIMEOUT"] = "120"

os.environ["LOOKERSDK_CLIENT_ID"] =  "client"
os.environ["LOOKERSDK_CLIENT_SECRET"] = "secret"

# Group ID You need write the grouop id
GRUPO_ID_TARGET = "126"

print("✅ All environment variables for the SDK are configured.")
print("-" * 50)

try:
    sdk = looker_sdk.init40()
    print("✅ Connection with Looker SDK (v4.0) established and authenticated.")
except Exception as e:
    print(f"❌ Error initializing SDK/Authentication: {e}")
    exit() # We stop execution if authentication fails

def get_all_users() -> Sequence[ml.User]:
    """
    Returns a list of all users using sdk.all_users().
    """
    users = sdk.all_users(fields="id")
    return users


    return response


print("-" * 50)
print("🚀 Retrieving and listing all user IDs...")

lista_de_usuarios = get_all_users()

if lista_de_usuarios:
    print(f"\nTotal users found: {len(lista_de_usuarios)}")
    print("\nUser IDs:")

    # Iterate over the list of User objects (ml.User) returned by the SDK
    for user in lista_de_usuarios:
        # The 'user' object is an instance of the ml.User (Looker SDK Model) model
        print(f" {user.id},")
        try:
        # 1. Create the body object: ml.GroupIdForGroupUserInclusion(user_id=214)
          inclusion_body = ml.GroupIdForGroupUserInclusion(
            user_id=user.id
          )
          # 2. Call the SDK method
          usuario_agregado = sdk.add_group_user(
            group_id=GRUPO_ID_TARGET,
            body=inclusion_body
          )

        # 3. Show the result
          print("\n✅ User added successfully!")
          print(f"The user {usuario_agregado.id}  has been added to the group {GRUPO_ID_TARGET}.")

        except looker_sdk.error.SDKError as e:
          print(f"\n❌ SDK error adding user {user.id} to the group {GRUPO_ID_TARGET}: {e}")
        except Exception as e:
          print(f"\n❌ Unexpected error: {e}")


else:
    print("\n⚠️ The user list is empty or the call failed (check the terminal for API errors).")
