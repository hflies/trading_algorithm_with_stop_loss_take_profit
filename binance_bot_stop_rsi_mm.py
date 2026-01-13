import time
from binance.client import Client
import pandas as pd
from ta.trend import SMAIndicator

# Configuración de Binance API
API_KEY = "YOUR API KEY"
API_SECRET = "YOUR PASS API KEY"
client = Client(API_KEY, API_SECRET)

# Configuración inicial
SYMBOL = "BNBUSDT"  # Cambiar a la criptomoneda deseada
QUANTITY = 0.07  # Cantidad a comprar/vender
PROFIT_TARGET = 0.04  # 4% de rentabilidad
STOP_LOSS = 0.02  # 2% de pérdida máxima

# Función para obtener datos históricos
def get_historical_data(symbol, interval, limit=100):
    klines = client.get_klines(symbol=symbol, interval=interval, limit=limit)
    df = pd.DataFrame(klines, columns=[
        "timestamp", "open", "high", "low", "close", "volume", "close_time",
        "quote_asset_volume", "number_of_trades", "taker_buy_base", "taker_buy_quote", "ignore"
    ])
    df["close"] = df["close"].astype(float)
    return df

# Función para ejecutar órdenes
def place_order(symbol, side, quantity):
    try:
        order = client.create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        print(f"Orden ejecutada: {side} {quantity} {symbol}")
        return float(order["fills"][0]["price"])
    except Exception as e:
        print(f"Error al ejecutar la orden: {e}")
        return None

# Ciclo principal
compra_precio = None
venta_precio = None

while True:
    try:
        # Obtener datos
        data = get_historical_data(SYMBOL, "1m")
        close_prices = data["close"]

        # Calcular indicadores de medias móviles
        sma_20 = SMAIndicator(close_prices, 20).sma_indicator()
        sma_5 = SMAIndicator(close_prices, 5).sma_indicator()

        # Estrategia de compra
        if sma_5.iloc[-1] > sma_20.iloc[-1] and compra_precio is None:
            print("Señal de compra detectada")
            compra_precio = place_order(SYMBOL, "BUY", QUANTITY)
            if compra_precio:
                print(f"Precio de compra: {compra_precio}")

        # Estrategia de venta
        if compra_precio is not None:
            start_time = time.time()  # Guardamos el tiempo de inicio
            while time.time() - start_time < 60:  # Loop durante 60 segundos
                # Consultamos el precio actual cada 5 segundos
                time.sleep(5)
                current_price = close_prices.iloc[-1]  # Precio actual

                # Condiciones de venta por medias móviles
                if sma_20.iloc[-1] > sma_5.iloc[-1]:
                    print("Señal de venta detectada por medias móviles")
                    venta_precio = place_order(SYMBOL, "SELL", QUANTITY)
                    if venta_precio:
                        print(f"Precio de venta: {venta_precio}")
                        rentabilidad = (venta_precio - compra_precio) / compra_precio * 100
                        print(f"Rentabilidad: {rentabilidad:.2f}%")
                        compra_precio = None  # Reiniciar precio de compra
                        break

                # Condiciones de venta por rentabilidad o pérdida
                if (current_price <= compra_precio * (1 - STOP_LOSS)) or (current_price >= compra_precio * (1 + PROFIT_TARGET)):
                    print("Señal de venta por rentabilidad o pérdida")
                    venta_precio = place_order(SYMBOL, "SELL", QUANTITY)
                    if venta_precio:
                        print(f"Precio de venta: {venta_precio}")
                        rentabilidad = (venta_precio - compra_precio) / compra_precio * 100
                        print(f"Rentabilidad: {rentabilidad:.2f}%")
                        compra_precio = None  # Reiniciar precio de compra
                        break

        # Esperar el siguiente intervalo
        time.sleep(5)

    except Exception as e:
        print(f"Error en el ciclo principal: {e}")
        time.sleep(5)
