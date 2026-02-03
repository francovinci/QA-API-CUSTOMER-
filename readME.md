# 🛒 Cloths Review API - De la teoría al código

¡Hola! 👋 Este es un proyecto que armé para poner en práctica lo que aprendí sobre APIs y QA. No solo quería aprender a testearlas, sino también **construir la mía propia** para entender qué pasa "detrás de escena" cuando mandamos un request desde Postman.

## 🚀 ¿Qué hace este proyecto?
Es un backend sencillo construido con **Flask** que gestiona reseñas de ropa. 
Lo interesante es que no usa una base de datos compleja: toda la información se guarda en un archivo `cloths.csv`, la cual puede migrar a SQL. 
Esto me permitió practicar cómo validar que los datos lleguen limpios antes de escribirlos en el archivo (¡nada de filas vacías o datos rotos!).

## 🛠️ Mi "Caja de Herramientas"
Para este proyecto usé un mix de tecnologías que me ayudaron a cerrar el círculo de desarrollo y testing:
* **Python & Flask:** Para crear los endpoints y la lógica de validación.
* **Postman:** Mi centro de operaciones para diseñar los tests.
* **Newman:** Para llevar esos tests a la consola y automatizarlos.
* **htmlextra:** Porque a todos nos gusta un buen reporte visual que sea fácil de leer.

## 🧪 El desafío de QA
Lo que más me gustó fue implementar **Data Driven Testing**. En lugar de testear un caso por uno, usé archivos externos para "bombardear" la API con distintos escenarios y ver cómo respondía. 
Validé desde los típicos `Status Codes` hasta mensajes de error personalizados para que el usuario siempre sepa qué hizo mal.

## 📖 Cómo probarlo
Si querés probar el código:

**Levantá el servidor:**
   Primero, instalá Flask y activá la API:
   ```bash
   pip install -r requirements.txt
   python app.py

**Ejecutá los tests (Automation): **
Una vez que la API esté corriendo, usé Newman para ejecutar toda la suite de pruebas de Postman y generar el reporte HTML:

Bash
newman run tests/mi_coleccion.json -r htmlextra