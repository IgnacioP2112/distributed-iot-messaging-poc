import pika
import cv2
import base64
import numpy as np
import os

RABBITMQ_HOST = 'localhost'
QUEUE_NAME = 'camara_jaula_1'
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '../data/output')

def procesar_mensaje(ch, method, properties, body):
    print(f"[*] Mensaje recibido de la jaula. Decodificando...")
    
    # 1. Convertir el texto gigante (Base64) de vuelta a bytes
    imagen_bytes = base64.b64decode(body)
    
    # 2. Reconstruir los píxeles usando NumPy y OpenCV
    nparr = np.frombuffer(imagen_bytes, np.uint8)
    imagen = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # 3. Guardar la imagen física en la carpeta de salida
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    ruta_guardado = os.path.join(OUTPUT_DIR, 'salmon.jpg')
    cv2.imwrite(ruta_guardado, imagen)
    
    print(f"[V] ¡Imagen reconstruida y guardada en: {ruta_guardado}!")
    
    # 4. Avisar a RabbitMQ que el trabajo terminó para que borre el mensaje de la cola
    ch.basic_ack(delivery_tag=method.delivery_tag)

def iniciar_worker():
    print("[*] Iniciando Servidor Central (Worker)...")
    connection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST))
    channel = connection.channel()

    # Nos aseguramos de que la cola exista
    channel.queue_declare(queue=QUEUE_NAME)

    # Le decimos a RabbitMQ qué función ejecutar cuando llegue un mensaje
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=procesar_mensaje)

    print(f"[*] Escuchando la cola '{QUEUE_NAME}'. Para salir presiona CTRL+C")
    channel.start_consuming()

if __name__ == '__main__':
    iniciar_worker()