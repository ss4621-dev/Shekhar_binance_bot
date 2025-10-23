import click
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('quantity')
@click.argument('limit_price')
@click.argument('stop_price')
@click.argument('stop_limit_price')
def place_oco_order(symbol, side, quantity, limit_price, stop_price, stop_limit_price):
    """
    Place an OCO (One-Cancels-Other) order on Binance Futures
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL
    QUANTITY: Order quantity
    LIMIT_PRICE: Take profit limit price
    STOP_PRICE: Stop loss trigger price
    STOP_LIMIT_PRICE: Stop loss limit price
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        quantity = OrderValidator.validate_quantity(quantity)
        limit_price = OrderValidator.validate_price(limit_price)
        stop_price = OrderValidator.validate_price(stop_price)
        stop_limit_price = OrderValidator.validate_price(stop_limit_price)
        
        client = BinanceConfig.get_client()
        
        logger.info(f"Placing OCO order: {side} {quantity} {symbol}")
        
        # Create limit order for take profit
        limit_order = client.futures_create_order(
            symbol=symbol,
            side='SELL' if side == 'BUY' else 'BUY',  # Opposite side for TP/SL
            type='LIMIT',
            quantity=quantity,
            price=limit_price,
            timeInForce='GTC'
        )
        
        # Create stop limit order for stop loss
        stop_order = client.futures_create_order(
            symbol=symbol,
            side='SELL' if side == 'BUY' else 'BUY',
            type='STOP_LOSS_LIMIT',
            quantity=quantity,
            price=stop_limit_price,
            stopPrice=stop_price,
            timeInForce='GTC'
        )
        
        logger.info(f"OCO orders placed - Limit: {limit_order}, Stop: {stop_order}")
        print(f"✅ OCO orders placed successfully!")
        print(f"Take Profit Order ID: {limit_order['orderId']}")
        print(f"Stop Loss Order ID: {stop_order['orderId']}")
        
    except Exception as e:
        error_msg = f"Error placing OCO order: {str(e)}"
        logger.error(error_msg)
        print(f"❌ {error_msg}")

if __name__ == '__main__':
    place_oco_order()