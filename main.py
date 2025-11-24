from archivo_csv import crear_csv, poner_usuario

print(crear_csv("coders.csv", ["nombre", "edad"]))
print(poner_usuario("coders.csv", ["nombre", "tipo de usuario", "edad"]))
print(poner_usuario("coders.csv", ["jhonatan", "coder",18])) 

from archivo_json import guardar_json
print(guardar_json("info.json",{"curso": "python","nivel": "intermedio"}))