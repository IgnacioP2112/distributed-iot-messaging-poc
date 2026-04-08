# Distributed IoT Messaging PoC (Salmon Farming Case Study)

Este repositorio contiene una **Prueba de Concepto (PoC)** diseñada para resolver el problema de transmisión de datos masivos (imágenes de alta resolución) desde entornos remotos con conectividad inestable.

##  El Desafío Técnico
En la industria acuícola, las cámaras en las jaulas generan grandes volúmenes de datos. Transmitir estos archivos directamente sobre redes intermitentes suele causar:
1. Cuellos de botella en el servidor central.
2. Pérdida de paquetes y corrupción de archivos.
3. Bloqueo de procesos en los sensores (productores).

## La Solución
Se implementó una **arquitectura orientada a eventos** utilizando un modelo Productor-Consumidor desacoplado por un broker de mensajería.

### Arquitectura del Sistema
- **Productor (Camera Simulator):** Captura imágenes, las serializa en formato **Base64** y las envía al broker.
- **Broker (RabbitMQ):** Administra las colas de mensajes, actuando como un amortiguador (buffer) que garantiza que ningún dato se pierda.
- **Consumidor (Worker Processor):** Escucha la cola de forma asíncrona, decodifica los datos y reconstruye la imagen.

## Stack Tecnológico
- **Lenguaje:** Python 3.10+
- **Mensajería:** RabbitMQ (Pika client)
- **Infraestructura:** Docker & Docker Compose
- **Visión Artificial:** OpenCV & NumPy
- **Entorno:** Linux (WSL2 / Ubuntu)

## Instalación y Ejecución

### Requisitos previos
- Docker y Docker Compose instalado.
- Python 3.10 o superior.

### Configuración
1. Clonar el repositorio:
   git clone https://github.com/tu-usuario/distributed-iot-messaging-poc.git
   cd distributed-iot-messaging-poc

2. Levantar la infraestructura (RabbitMQ):
   docker compose up -d

3. Instalar dependencias:
   pip install -r requirements.txt

### Ejecución
1. Iniciar el servidor central (Worker):
   python3 worker/worker_processor.py
2. En otra terminal, ejecutar el simulador de cámara:
   python3 producer/camera_simulator.py

## 📈 Resultados de la PoC
Se validó la resiliencia del sistema mediante pruebas de estrés, enviando ráfagas de 50+ imágenes concurrentes. El broker RabbitMQ administró el tráfico con éxito, entregando los mensajes al trabajador según su capacidad de procesamiento.