import os
import shutil

'''
(Documentacion generada por chatgpt y revisada por Jose Luis Izquierdo)
Función: organizar_carpetas

Autor: Jose Luis Izquierdo
Fecha última modificación: 27/10/2025

Descripción breve:
Organiza automáticamente los archivos de una carpeta según su tipo, moviéndolos a subcarpetas específicas.

Parámetros:
- carpeta_organizar (str): Ruta absoluta de la carpeta que se desea organizar.
- carpetas (dict): Diccionario donde cada clave es el nombre de la carpeta destino y cada valor
  es una lista de extensiones de archivos que deben moverse a esa carpeta.

Valor de retorno:
- None. La función realiza la organización directamente en el sistema de archivos.

Excepciones:
- FileNotFoundError: Si la ruta de la carpeta indicada no existe.
- PermissionError: Si no se tienen permisos para mover archivos o crear carpetas.
'''


### IMPORTANTE ###
# Las \ deben ser reemplazadas por / como en el ejemplo
carpeta_organizar:str = "C:/Users/AAAA/Downloads/" # Escribe aqui la ruta de la carpeta que desea organizar 

# Indica como quieres clasificar los archivos. 
# Clave: Nombre de la carpeta
# Valor(es): Extensiones que iran dentro de cada carpeta
# Este diccionario se puede modificar a gusto de cada usuario
carpetas:dict = {
    "Comprimidos": [".zip"],
    "Launchers": [".exe"],
    "Excel": [".xlsx"],
    "Videos": [".mp4"],
    "Imagenes": [".jpg", ".jpeg",]
} 
# ATENCION. Si modificado el diccionario asegurate que el ultimo par clave-valor
# *NO* tenga coma detras del '']'' de la lista de valores 



# Algoritmo que organiza los archivos de la ubicacion indicada en *carpeta_organizar*
# y los añade en las respectivas carpetas del diccionario *carpetas*
for f in os.listdir(carpeta_organizar): # f de file
    ruta_archivo = os.path.join(carpeta_organizar,f)
    if os.path.isfile(ruta_archivo):
        for c, e in carpetas.items(): # c de carpeta (clave) y e de extensiones (lista de valores)
            if any(f.lower().endswith(ext) for ext in e): # ext son las extensiones individuales de e
                carpeta_destino = os.path.join(carpeta_organizar, c)
                os.makedirs(carpeta_destino, exist_ok=True)
                shutil.move(ruta_archivo, os.path.join(carpeta_destino, f))
                break

