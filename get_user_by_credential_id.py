import looker_sdk
import os
import json
from looker_sdk.sdk.api40 import models as ml

# Environment configuration
os.environ["LOOKERSDK_BASE_URL"] = "<hostname >/"
os.environ["LOOKERSDK_API_VERSION"] = "4.0"
os.environ["LOOKERSDK_CLIENT_ID"] = "Client"
os.environ["LOOKERSDK_CLIENT_SECRET"] = "Secret"

try:
    sdk = looker_sdk.init40()
    print("Connection with Looker SDK established")
except Exception as e:
    print(f"Authentication error: {e}")
    exit()

print("-" * 50)


def get_user_by_id(user_id: str,target_role_id: str):
    ids_roles=""
    try:
        # 2. Call the 'user' method
        # The 'fields' parameter is optional; use it to request specific attributes
        user = create_user.user(
            fields="id, first_name, last_name, email, is_disabled,role_ids,sessions"
        )

        if user.role_ids:
            # Convertimos cada ID a string y los unimos con coma
            ids_roles = ", ".join(map(str, user.role_ids))
        sessiontype=str(type(user.sessions))

        if sessiontype != "<class 'list'>":
          print("Hay sesiones activas")

        print(f"User Found: {user.first_name} {user.last_name}")
        print(f"Email: {user.email}")
        print(f"Status: {'Disabled' if user.is_disabled else 'Active'}")
        print(f"Roles: {ids_roles}")



        return user
    except Exception as e:
        print(f"Error retrieving user {user_id}: {e}")

# Usage example
user_info = get_user_by_id("231","68")
#user_info = get_user_by_id("24","68")
