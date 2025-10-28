### LANGUAGE: ES
# FileShorter

FileShorter es un script en Python que organiza automáticamente los archivos de una carpeta según su extensión, moviéndolos a subcarpetas específicas definidas por el usuario.

## Características
- Clasifica archivos en subcarpetas según su tipo (ej. `.zip`, `.exe`, `.xlsx`, `.mp4`, `.jpg`).
- Permite personalizar las categorías y extensiones mediante un diccionario en el código.
- Crea automáticamente las carpetas de destino si no existen.
- Código sencillo y fácilmente editable.

## Ejemplo de uso
Supongamos que tienes la carpeta `Downloads` con archivos mezclados.  
El script moverá:
- `archivo.zip` → `Downloads/Comprimidos/`
- `setup.exe` → `Downloads/Launchers/`
- `video.mp4` → `Downloads/Videos/`
- `foto.jpg` → `Downloads/Imagenes/`

## Configuración
1. Edita la variable `carpeta_organizar` en el código para indicar la ruta de la carpeta que quieres organizar:
```python
   carpeta_organizar = "C:/Users/TU_USUARIO/Downloads/"
```
- Importante: usa / en lugar de \ en la ruta.

2. Modifica el diccionario carpetas para definir tus propias categorías y extensiones:
carpetas
```python
{
    "Comprimidos": [".zip"],
    "Documentos": [".pdf", ".docx"],
    "Imagenes": [".jpg", ".png"],
    "Videos": [".mp4", ".avi"]
}
```
**Asegúrate de que el último elemento no tenga coma final.**

## Ejecución
Ejecuta el script desde la terminal:

```bash
python fileshorter.py
```
## Posibles errores
**FileNotFoundError**: la ruta indicada en carpeta_organizar no existe.

**PermissionError**: no tienes permisos para mover archivos o crear carpetas.

## Estado del proyecto
Versión inicial (2025/10/27). Actualmente, la configuración solo puede modificarse editando el código.

## Autor
Jose Luis Izquierdo

Documentación generada con ayuda de ChatGPT y revisada por el autor.

---

### LANGUAGE: EN
# FileShorter

FileShorter is a Python script that automatically organizes the files in a folder based on their extension, moving them into user-defined subfolders.

## Features
- Sorts files into subfolders according to their type (e.g., `.zip`, `.exe`, `.xlsx`, `.mp4`, `.jpg`).
- Allows customization of categories and extensions through a dictionary in the code.
- Automatically creates destination folders if they do not exist.
- Simple and easily editable code.

## Example of use
Suppose you have the `Downloads` folder with mixed files.  
The script will move:
- `archivo.zip` → `Downloads/Comprimidos/`
- `setup.exe` → `Downloads/Launchers/`
- `video.mp4` → `Downloads/Videos/`
- `foto.jpg` → `Downloads/Imagenes/`

## Configuration
1. Edit the variable `carpeta_organizar` in the code to indicate the path of the folder you want to organize:
```python
   carpeta_organizar = "C:/Users/YOUR_USER/Downloads/"
```
- Important: use / instead of \ in the path.

2. Modify the carpetas dictionary to define your own categories and extensions:

```python
{
    "Comprimidos": [".zip"],
    "Documentos": [".pdf", ".docx"],
    "Imagenes": [".jpg", ".png"],
    "Videos": [".mp4", ".avi"]
}
```
**Make sure the last element does not have a trailing comma.**

# Execution
Run the script from the terminal:

```bash
python fileshorter.py
```
## Possible errors
**FileNotFoundError**: the path indicated in carpeta_organizar does not exist.

**PermissionError**: you do not have permissions to move files or create folders.

## Project status
Initial version (2025/10/27). Currently, configuration can only be modified by editing the code.

## Author
Jose Luis Izquierdo

Documentation generated with the help of ChatGPT and reviewed by the author.
