# Predicción de compra y monto

Aplicación educativa desarrollada con Streamlit para la sesión 12 del curso de Python. A partir de diez características de un cliente de comercio electrónico, predice si realizará una compra, muestra la probabilidad estimada de compra y calcula el monto que gastaría si compra.

## Modelos

- **Clasificación:** KNN, con 150 vecinos.
- **Regresión:** Random Forest, con 100 árboles y profundidad sin límite.
- Datos de entrenamiento: 1 000 clientes simulados de la sesión 11. Los modelos incluyen sus transformaciones de preprocesamiento y ya están entrenados. No se necesita el Excel ni volver a entrenar.

La probabilidad del clasificador no está calibrada. El monto es condicional a que ocurra una compra. Son resultados de un ejercicio didáctico.

Los dos pipelines fueron reproducidos con la base, semilla, particiones y parámetros ganadores de la sesión 11. Se verificó la coincidencia de las métricas de prueba y los resultados del cliente de ejemplo.

## Archivos

| Archivo | Función |
|---|---|
| app.py | Interfaz y predicciones |
| clasificador.joblib | Pipeline de clasificación entrenado |
| regresor.joblib | Pipeline de regresión entrenado |
| requirements.txt | Dependencias necesarias |
| README.md | Descripción e instrucciones |
| instalar.bat | Instala las dependencias en Windows |
| abrir_app.bat | Ejecuta Streamlit en Windows |

## 1. Ejecutar en Windows

Usa Python 3.12, la versión con la que se reprodujeron y probaron los modelos.

1. Descomprime el ZIP en una carpeta.
2. Haz doble clic en instalar.bat una sola vez.
3. Haz doble clic en abrir_app.bat.
4. En el navegador, pulsa Predecir. Con los valores iniciales debe aparecer una probabilidad de compra de 75.33 % y un monto condicional de S/ 393.01.

Alternativa desde CMD, dentro de la carpeta:

```bat
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
```

Para detener el servidor, presiona Ctrl+C en CMD. Si el comando py -3.12 no funciona, instala Python 3.12 o verifica que esté disponible ejecutando py -0p.

## 2. Subir a GitHub

1. Ingresa a https://github.com/ y crea un repositorio nuevo, por ejemplo **prediccion-compras**.
2. Puedes hacerlo público para que tus estudiantes accedan. El proyecto contiene exclusivamente datos simulados en los modelos. No subas credenciales ni datos privados.
3. No inicialices un README adicional: ya está incluido en esta carpeta.
4. Carga los archivos descomprimidos en la raíz del repositorio (no subas el ZIP). En particular, deben estar app.py, clasificador.joblib, regresor.joblib, requirements.txt y README.md. Los dos BAT son opcionales para GitHub.
5. Registra los cambios (commit).

## 3. Publicar en Streamlit Community Cloud

1. Ingresa a https://share.streamlit.io/ y conecta tu cuenta de GitHub.
2. Selecciona Create app y la opción para desplegar una aplicación desde un repositorio existente.
3. Indica tu repositorio, rama main (o tu rama real) y archivo principal app.py.
4. En Advanced settings, selecciona **Python 3.12**.
5. Pulsa Deploy. Streamlit instalará las dependencias del requirements.txt.
6. Prueba Predecir y comparte el enlace generado con tus estudiantes.

GitHub aloja el código y los archivos; Streamlit Community Cloud ejecuta la aplicación.

Referencias:
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
- https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
