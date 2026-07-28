# password_manager.py

from cryptography.fernet import Fernet
from datetime import datetime
import os

from config import PASSWORD_FILE


KEY_FILE = "key.key"


class PasswordManager:


    def __init__(self):

        self.file = PASSWORD_FILE

        self.key = self.load_key()

        self.cipher = Fernet(
            self.key
        )


    # -------------------------
    ## -------------------------
    # Create / Load Encryption Key
        # -------------------------

    def load_key(self):

        # Create new key if not available
        if not os.path.exists(KEY_FILE):

            key = Fernet.generate_key()

            with open(
                KEY_FILE,
                "wb"
            ) as file:

                file.write(key)

            return key


        # Read existing key
        with open(
            KEY_FILE,
            "rb"
        ) as file:

            key = file.read()


        # Check whether key is valid
        try:

            Fernet(key)

            return key


        except Exception:

            print("Invalid key detected. Creating new key...")


            key = Fernet.generate_key()

            with open(
                KEY_FILE,
                "wb"
            ) as file:

                file.write(key)


            return key


    # -------------------------
    # Save Password
    # -------------------------

    def save_password(
            self,
            password
    ):


        data = (
            f"""Date: {datetime.now()}
            Password: {password}
            ----------------------
            """
        )


        encrypted = self.cipher.encrypt(
            data.encode()
        )


        with open(
            self.file,
            "ab"
        ) as file:

            file.write(
                encrypted + b"\n"
            )


        return True



    # -------------------------
    # View Passwords
    # -------------------------

    def get_passwords(self):

        passwords = []


        if not os.path.exists(
            self.file
        ):

            return []


        with open(
            self.file,
            "rb"
        ) as file:


            for line in file:


                decrypted = self.cipher.decrypt(
                    line.strip()
                )


                passwords.append(
                    decrypted.decode()
                )


        return passwords



    # -------------------------
    # Delete Vault
    # -------------------------

    def clear_passwords(self):

        open(
            self.file,
            "wb"
        ).close()