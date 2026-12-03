# integracion_sistema_control

# Fase I: Integración Modular en Repositorio Central

## 1. Descripción del proyecto

Este proyecto tiene como finalidad integrar diferentes scripts
de control y procesamiento de datos en una arquitectura de
software modular centralizada en GitHub.

Se busca organizar, documentar y validar los códigos mediante
el control de versiones y las buenas prácticas de programación.

## 2. Objetivo general

Integrar los módulos de control de presión, consulta del sensor
MPU6050 y filtrado de ruido térmico en un único repositorio.

## 3. Módulos del proyecto

### Módulo 1: Control de presión
Permite supervisar valores de presión mediante condiciones
lógicas y una simulación de control.

### Módulo 2: Sensor MPU6050
Contiene un diccionario de registros y funciones para consultar
la información del sensor.

### Módulo 3: Filtrado térmico
Procesa lecturas de temperatura mediante un algoritmo
de promedio acumulado.

## 4. Estructura del repositorio

- main.py
- modulos/
  - __init__.py
  - control_presion.py
  - sensor_mpu6050.py
  - filtrado_termico.py
- datos/
  - __init__.py
  - diccionario_registros.py
- tests/
  - test_presion.py
  - test_mpu6050.py
  - test_temperatura.py

## 5. Tecnologías utilizadas

- Python
- Git
- GitHub

## 6. Pruebas de funcionamiento

Se implementaron pruebas automáticas utilizando unittest
para verificar los módulos de presión, sensor MPU6050
y filtrado térmico.

## 7. Control de versiones

El proyecto utiliza Git y GitHub para registrar cambios,
organizar versiones y facilitar la integración de los módulos.

## 8. Resultado esperado

Obtener una arquitectura modular organizada, documentada,
reutilizable y preparada para futuras etapas de desarrollo.
