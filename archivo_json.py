import json

def guardar_json(nombre, data):
    with open(nombre, "w") as f:
        json.dump(data, f, indent=4)