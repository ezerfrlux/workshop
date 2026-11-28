# Refactorizar validator.py con programcion orientada a objetos

class Password:
    def __init__(self, password):

        # Asigamos el valor de password
        self.password = password

        # Verificamos si la password tiene 8 caracteres minimo y 12 maximo
        if len(password) > 12 or len(password) < 8:
            print("Password must have min 8 characters and max 12 characters.")
            return

        elif not any(character.isdigit() for character in password):
            print("Password must have a number.")
            return

        elif not any(character.isupper() for character in password):
            print("Password must have one uppercase letter.")
            return

                
my_password = Password(input("Type your password: "))
