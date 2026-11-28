# Refactorizar validator.py con programcion orientada a objetos

class Password:
    def __init__(self, password):

        # Asigamos el valor de password
        self.password = password

        # Verificamos si la password tiene 8 caracteres minimo y 12 maximo
        if len(password) > 12 or len(password) < 8:
            print("Password must have min 8 characters and max 12 characters.")
            return

        # Verificamos si la password tiene numero
        elif not any(character.isdigit() for character in password):
            print("Password must have a number.")
            return

        # Verificamos si la password tiene mayusculas
        elif not any(character.isupper() for character in password):
            print("Password must have one uppercase letter.")
            return

        sequence = [f"{i}{i+1}{i+2}" for i in range(1,8)]

        if any(seq in password for seq in sequence):
            return

my_password = Password(input("Type your password: "))
