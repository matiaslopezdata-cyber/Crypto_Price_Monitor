import requests
import time
from datetime import datetime

# ==========================================
# CONFIGURACIÓN DEL MONITOR
# ==========================================
CRIPTO_A_MONITOREAR = "ethereum"
MONEDA_FIAT = "usd"
# El programa lanzará una alerta si el precio supera este valor
UMBRAL_DE_ALERTA = 3500  
TIEMPO_ESPERA_SEGUNDOS = 15

# ==========================================
# LÓGICA PRINCIPAL
# ==========================================

def obtener_precio(cripto, fiat):
    """
    Consulta la API de CoinGecko para obtener el precio en tiempo real.
    """
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={cripto}&vs_currencies={fiat}"
    
    try:
        respuesta = requests.get(url)
        respuesta.raise_for_status()
        datos = respuesta.json()
        return datos[cripto][fiat]
    except Exception as e:
        print(f"Error al conectar con la API: {e}")
        return None

def iniciar_monitoreo():
    """
    Bucle infinito que revisa el precio cada X segundos.
    """
    print("==========================================")
    print(f"  MONITOR CRIPTO ACTIVO: {CRIPTO_A_MONITOREAR.upper()}")
    print("==========================================\n")
    
    while True:
        hora_actual = datetime.now().strftime("%H:%M:%S")
        precio_actual = obtener_precio(CRIPTO_A_MONITOREAR, MONEDA_FIAT)
        
        if precio_actual:
            mensaje = f"[{hora_actual}] {CRIPTO_A_MONITOREAR.capitalize()}: ${precio_actual} {MONEDA_FIAT.upper()}"
            print(mensaje)
            
            if precio_actual > UMBRAL_DE_ALERTA:
                print(f"  >>> ¡ALERTA! El precio ha superado la barrera de los ${UMBRAL_DE_ALERTA} <<<")
        else:
            print(f"[{hora_actual}] Reintentando conexión...")
            
        time.sleep(TIEMPO_ESPERA_SEGUNDOS)

if __name__ == "__main__":
    try:
        iniciar_monitoreo()
    except KeyboardInterrupt:
        print("\nMonitor detenido manualmente por el usuario.")