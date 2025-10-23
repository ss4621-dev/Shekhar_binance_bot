import click
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('quantity')
@click.argument('price')
@click.argument('stop_price')
def place_stop_limit_order(symbol, side, quantity, price, stop_price):
    """
    Place a stop-limit order on Binance Futures
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL  
    QUANTITY: Order quantity
    PRICE: Limit price
    STOP_PRICE: Stop price trigger
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        quantity = OrderValidator.validate_quantity(quantity)
        price = OrderValidator.validate_price(price)
        stop_price = OrderValidator.validate_price(stop_price)
        
        client = BinanceConfig.get_client()
        
        logger.info(f"Placing stop-limit order: {side} {quantity} {symbol} @ {price} (stop: {stop_price})")
        
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='STOP_LOSS_LIMIT',
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce='GTC'
        )
        
        logger.info(f"Stop-limit order placed: {order}")
        print(f"✅ Stop-limit order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        
    except Exception as e:
        error_msg = f"Error placing stop-limit order: {str(e)}"
        logger.error(error_msg)
        print(f"❌ {error_msg}")

if __name__ == '__main__':
    place_stop_limit_order()