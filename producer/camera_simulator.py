import pika
import cv2
import base64
import os
import time

RABBITMQ_HOST = 'localhost'
QUEUE_NAME = 'camara_jaula_1'
IMAGE_PATH = os.path.join(os.path.dirname(__file__), '../data/input/salmon.jpg')

def capturar_y_enviar():
    print(f"[*] Iniciando simulador de cámara (Modo Ráfaga)...")
    
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST))
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME)

        if not os.path.exists(IMAGE_PATH):
            print(f"[ERROR] No se encontró la foto en {IMAGE_PATH}")
            return

        imagen = cv2.imread(IMAGE_PATH)
        _, buffer = cv2.imencode('.jpg', imagen)
        imagen_texto = base64.b64encode(buffer).decode('utf-8')

        # --- AQUI ESTÁ EL CAMBIO: El Bucle de 50 fotos ---
        cantidad_fotos = 50
        print(f"[*] Disparando ráfaga de {cantidad_fotos} fotos...")
        
        for i in range(1, cantidad_fotos + 1):
            channel.basic_publish(
                exchange='',
                routing_key=QUEUE_NAME,
                body=imagen_texto
            )
            print(f"[>] Foto {i}/{cantidad_fotos} enviada a la central.")
            time.sleep(0.05) # Una pequeña pausa de milisegundos entre fotos
            
        print(f"[V] ¡Ráfaga enviada con éxito!")
        connection.close()
        
    except pika.exceptions.AMQPConnectionError:
        print("[ERROR] No se pudo conectar a RabbitMQ.")

if __name__ == '__main__':
    capturar_y_enviar()