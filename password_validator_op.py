# Refactorizar validator.py con programcion orientada a objetos

class Password:
    def __init__(self, password):
        
        self.password = password

        # Verificamos si la password tiene 8 caracteres minimo y 12 maximo
        print(len(password))
        if len(password) > 12 or len(password) < 8:
            print("Password must have min 8 characters and max 12 characters.")
            return

        print("Password created succesfully!")
                
my_password = Password("1234567891012344")
