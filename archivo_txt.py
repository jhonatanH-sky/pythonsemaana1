def crear_archivo(nombre):
    with open(nombre, "w") as file:
        file.write("archivo creado")
        return f"archivo(nombre) creado correctamente"
    
def agregar_linea(nombre, text):
    with open(nombre, "a") as file:
        file.write(text)
        return "linea agregada"
    
def leer_archivo(nombre):
    with open(nombre, "r") as file: 
        return file.read()