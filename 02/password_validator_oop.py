# Refactorizar validator.py con programcion orientada a objetos

class Password:
    def __init__(self):
        password = input("Type your password: ")
        self.password = password

    """
    Funcion para encontrar caracteres repetidos
    dentro de password 
    """
    def password_has_repeated_characters(self, password):

        """
        Iteramos el password con for, extraemos el indice y el caracter
        de el password, si el indice es 0 y 1, y no ejecutamos nada
        lo que pasa es que puede encontrar una secuencia accidental desde
        el -2 y -1 que en este caso no queremos validar
        """

        for i, characters in enumerate(password):
            if i == 0:
                pass

            elif i == 1:
                pass

            elif password[i - 2] == password[i -1] == password[i]:
                print("Password must not have repeated characters", characters*3)
                return True
        return False

    def password_has_sequences(self, password):
        sequences = [f"{i}{i+1}{i+2}" for i in range(1,8)]

        if any(seq in password for seq in sequences):
            print("Password must not have sequences 123 234 345...")
            exit()
        else: 
            return False

    def password_enough_characters(self, password, minc, maxc):
        if len(password) > maxc or len(password) < minc:
            print(f"Password must have min: {minc} characters and max: {maxc} characters")
            exit()
        else: 
            return True

    def password_has_number(self, password):
        if any(character.isdigit() for character in password):
            return True
        else: 
            print("Password must have a number")
            exit()

    def password_has_upper(self, password):
        if any(character.isupper() for character in password):
            return True
        else:
            print("Password must have an upper letter")
            exit()
    
    def validate(self):
        MIN_LENGTH = 8
        MAX_LENGTH = 12
        self.password_enough_characters(self.password, MIN_LENGTH, MAX_LENGTH)
        self.password_has_number(self.password)
        self.password_has_upper(self.password)
        self.password_has_sequences(self.password)
        self.password_has_repeated_characters(self.password)
        print("Password Created Succesfully")

my_password = Password().validate()
