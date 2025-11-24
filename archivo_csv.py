import csv

def crear_csv (nombre, encabezado):
    with open(nombre, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(encabezado)
        
import csv

def poner_usuario(usuario, tipo_usuario, edad):
    with open(usuario, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(tipo_usuario)
        writer.writerow(edad)








