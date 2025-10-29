# Manual de Instalación y Uso

## 1. Introducción

Este documento proporciona las instrucciones necesarias para la instalación, configuración y operación del Sistema de diagnóstico de fallas en Drones.

El manual está dividido en dos secciones:
* **Manual de Instalación:** Dirigido a personal técnico que necesite desplegar la aplicación en un entorno local.
* **Manual de Usuario:** Dirigido a los usuarios finales (operarios, técnicos de mantenimiento) que interactuarán con el sistema.

## 2. Manual de Instalación

### Requisitos Previos

Antes de comenzar, asegúrese de tener instalado el siguiente software en su sistema:
* **Python** (versión 3.0 o superior).
* **pip** (el gestor de paquetes de Python, usualmente incluido).
* **Git** (para clonar el repositorio).

### Pasos de Instalación

1.  **Clonar el Repositorio:**
    Abra una terminal o línea de comandos y ejecute el siguiente comando para descargar los archivos del proyecto:
    ```bash
    git clone https://github.com/lotussjuice/drone-failure-diagnosis.git
    ```
    Por defecto también puede descargar el RAR y ejecutar directamente.

2.  **Navegar al Directorio del Proyecto:**
    Acceda a la carpeta que se acaba de descargar:
    ```bash
    cd drone-failure-diagnosis
    ```

3.  **Instalar las Dependencias:**
    El proyecto requiere ciertas librerías de Python. Instálelas directamente ejecutando:
    ```bash
    pip install Flask
    ```

4.  **Ejecutar la Aplicación:**
    Una vez instaladas las dependencias, inicie el servidor de Flask:
    ```bash
    python app.py
    ```

5.  **Verificación:**
    Si la instalación fue exitosa, la terminal mostrará un mensaje indicando que el servidor está corriendo, usualmente en `http://127.0.0.1:5000/`.

## 3. Manual de Usuario

### Acceso al Sistema

Una vez que el servidor esté en funcionamiento (ver paso 5 de instalación), abra un navegador web (como Chrome, Firefox, etc.) y acceda a la siguiente dirección:

`http://127.0.0.1:5000/`

### Proceso de Diagnóstico

La interfaz principal del sistema está diseñada para ser intuitiva y sigue un flujo de trabajo lineal:

1.  **Identificación de fallas:**
    En la página principal, se le presentará un formulario con una lista de "Hechos" comunes en drones (ej: "El dron no enciende", "Vibración alta", "LED parpadeante").

2.  **Selección de Hechos:**
    Marque las casillas (checkboxes) correspondientes a **todos** las fallas que ha observado en el dron.

3.  **Envío para Análisis:**
    Una vez seleccionados todos los hechos pertinentes, presione el botón "Diagnosticar" (o similar).

### Interpretación de Resultados

Tras enviar el formulario, el sistema procesará los hechos ingresados a través de su motor de inferencia y mostrará una página de resultados:

* **Diagnóstico Encontrad:** El sistema mostrará la conclusión más probable que coinciden con el conjunto de errores seleccionados.
* **Ausencia de Diagnóstico:** Si el conjunto de síntomas no coincide con ninguna regla predefinida en la base de conocimiento, el sistema mostrará un mensaje indicando que no se pudo encontrar un diagnóstico concluyente.

### Consulta de Historial

El sistema provee una seccion para consultar los diagnósticos realizados previamente:

1.  Navegue a la sección "Historial".
2.  La página mostrará una tabla con los registros de diagnósticos.

## 4. Gestión de la Base de Conocimiento (Avanzado)

Una de las características clave de este sistema es que su conocimiento (las reglas de diagnóstico) está almacenado en un archivo externo `base_conocimiento.json`.
.
* **Modificación:** Técnicos expertos o administradores del sistema pueden **editar este archivo JSON** para añadir nuevas reglas, modificar diagnósticos existentes o eliminar reglas obsoletas.
* **Estructura de Regla (Ejemplo):**
    ```json
    {
      "reglas": [
        {
          "hechos": ["El dron no enciende", "Batería con voltaje bajo"],
          "conclusion": "Diagnóstico: Falla en la batería. Causa: Batería descargada o dañada."
        },
        {
          "hechos": ["Vibración alta", "Ruido anormal del motor"],
          "conclusion": "Diagnóstico: Falla mecánica en motor. Causa: Hélice desbalanceada o motor dañado."
        }
      ]
    }
    ```
* **Importante:** Es posible que deba reiniciar el servidor (detener y volver a ejecutar `python app.py`) para que los cambios en el archivo JSON surtan efecto.