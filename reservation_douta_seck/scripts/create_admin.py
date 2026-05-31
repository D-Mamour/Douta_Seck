from config.database import Database
from services.auth_service import AuthService


auth_service = AuthService()

login = input("Login : ")
password = input("Mot de passe : ")

hashed_password = auth_service.hash_password(password)

connection = Database.get_connection()
cursor = connection.cursor()

query = """
INSERT INTO admins(login, mot_de_passe)
VALUES(%s, %s)
"""

cursor.execute(
    query,
    (login, hashed_password)
)

connection.commit()
connection.close()

print("Admin créé avec succès.")
