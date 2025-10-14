# 🧾 Bitácora del Proyecto 1 – Operaciones Básicas

**Autor:** Heiner Guillén  
**Fecha de inicio:** Octubre 2025  
**Entorno:** Miniconda + VS Code  
**Versión:** 1.0  

---

## Día 1 – Estructura y configuración
- cree estructura base main, docs, modules
-ctrl + shift + v permite en file .md ver profesionalmente
- Creé las carpetas principales del proyecto (`main`, `modules`, `docs`, `tests`, `data`).
- Configuré el entorno en VS Code y verifiqué Miniconda.
- Entendi porque suelen usar colab o jupyter para pruebas: basicamente es mas sencillo hacer pruebas
-Estructure bien el proyecto sin embargo falle en primeras pruebas: 1. hay que establecer enn la termial cd para la ruta 2. hay que usar python como palabra reservada ejemplo python main/main.py
-python no encontraba modules, asi que se uso antes de importacion las lineas de codido: 
        import sys
        import os
        sys.path.append(os.path.dirname(os.path.dirname(__file__)))
        from modules import operaciones
-se agrego try except para controlar el ingreso de letar u otro y que sea causa de que programa falla
-try funciona basicamente como un detector automatico y muestra un error por medio de except para tener claridad de lo que paso. En este caso, try sabe que se debe cumplir que registro de usuario debe ser integer, a detectar él por su cuenta genera la alerta y al estar en un bucle como while entonces permite que el programa se sostenga

