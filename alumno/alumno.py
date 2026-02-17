class alumno:
    def __init__(self, nombre, apellido, edad, matricula):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.matricula = matricula

    def get_nombre(self):
        return self.nombre

    def saludar(self):
        return "Hola mundo mi nombre {}. ¿Cómo estás?, Mi edad es: {}".format(self.nombre, self.edad)