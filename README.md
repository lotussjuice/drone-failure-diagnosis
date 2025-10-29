# Sistema Experto para Diagnóstico de Fallas en Drones

Este repositorio contiene el código fuente de un prototipo de sistema diseñado para el diagnóstico de fallas técnicas en drones. El proyecto utiliza un motor de inferencia basado en reglas para analizar un conjunto de síntomas observables y determinar las causas probables de un mal funcionamiento.

El desarrollo se fundamenta en la metodología **CommonKADS**, utilizada para la modelación y estructuración del conocimiento experto en el dominio específico de la operación y mantenimiento de drones.

## Contexto del Proyecto

Este sistema fue desarrollado como parte del Avance Práctico 3 para la asignatura de Inteligencia Artificial de la carrera de Ingeniería Civil en Informática de la Universidad del Bío-Bío (Año 2025).

## Características Principales

* **Diagnóstico Basado en Reglas:** Utiliza un conjunto de reglas (SI-ENTONCES) para inferir conclusiones a partir de hechos.
* **Motor de Inferencia:** Implementa un mecanismo de encadenamiento para evaluar los síntomas ingresados.
* **Base de Conocimiento Externalizada:** Las reglas de diagnóstico se almacenan en un archivo JSON, permitiendo su modificación y mantenimiento sin alterar el código fuente de la aplicación.
* **Interfaz Web:** Proporciona un formulario web simple para que los usuarios (operarios o técnicos) seleccionen los síntomas observados.
* **Registro Histórico:** Almacena cada diagnóstico realizado en una base de datos SQLite para futura consulta y trazabilidad.

## Pila Tecnológica (Technology Stack)

* **Lenguaje Backend:** **Python 3.x**
* **Framework Web:** **Flask**
    * Utilizado para gestionar las rutas del servidor, recibir las solicitudes del usuario y ejecutar el motor de inferencia.
* **Base de Datos:** **SQLite**
    * Empleada para la persistencia de datos, almacenando un historial de todos los diagnósticos generados.
* **Base de Conocimiento:** **JSON**
    * Formato elegido para estructurar y almacenar de forma declarativa las reglas (hechos y conclusiones) que utiliza el motor.
* **Frontend:** **HTML, CSS**
    * Utilizados para construir la interfaz de usuario (formulario de síntomas y vista de resultados).

## Instalación y Uso

Para instrucciones detalladas sobre cómo configurar el entorno, instalar las dependencias y operar el sistema, por favor consulte el archivo [MANUAL.md](MANUAL.md).

## Autores

* Miguel Bustamante B.
* Bryan Correa C.
* Matias Figueroa S.