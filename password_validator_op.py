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

        # Secuencias 123 234 345 etc.
        sequence = [f"{i}{i+1}{i+2}" for i in range(1,8)]

        # Revisamos si hay secuencias en password 
        if any(seq in password for seq in sequence):
            print("Password must not have sequences 123, 234, 345 etc.")
            return


        self.has_repeated_characters = self.find_repeated_characters()

        if self.has_repeated_characters:
            return
        else:
            print("Password Created Succesfully!")

    """
    Funcion para encontrar caracteres repetidos
    dentro de password 
    """
    def find_repeated_characters(self):
        password = self.password

        """
        Iteramos el password con for, extraemos el indice y el caracter
        de el password, si el indice es 0 y 1, y no ejecutamos nada
        lo que pasa es que puede encontrar una secuencia accidental desde
        el -2 y -1 que en este caso no queremos validar
        """
        
        for i, characters in enumerate(password):
            if i == 0 and i == 1:
                pass

            elif password[i - 2] == password[i -1] == password[i]:
                print("Password must not have repeated characters", characters*3)
                return True
        return False

my_password = Password(input("Type your password: "))
