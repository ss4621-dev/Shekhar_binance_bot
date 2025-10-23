import click
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('quantity')
@click.argument('price')
def place_limit_order(symbol, side, quantity, price):
    """
    Place a limit order on Binance Futures
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL
    QUANTITY: Order quantity
    PRICE: Limit price
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        quantity = OrderValidator.validate_quantity(quantity)
        price = OrderValidator.validate_price(price)
        
        client = BinanceConfig.get_client()
        
        # Get current price for context
        ticker = client.futures_symbol_ticker(symbol=symbol)
        current_price = float(ticker['price'])
        
        logger.info(f"Placing limit order: {side} {quantity} {symbol} @ {price} (current: {current_price})")
        
        print(f"📊 Current {symbol} price: ${current_price:,.2f}")
        print(f"💡 Your limit price: ${price:,.2f}")
        
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            quantity=quantity,
            price=str(price),  # Convert to string as API expects
            timeInForce='GTC'
        )
        
        logger.info(f"Limit order placed: {order}")
        print(f"✅ Limit order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        print(f"Side: {order['side']}")
        print(f"Quantity: {order['origQty']}")
        print(f"Price: ${float(order['price']):,.2f}")
        print(f"Status: {order['status']}")
        
    except Exception as e:
        error_msg = f"Error placing limit order: {str(e)}"
        logger.error(error_msg, exc_info=True)
        print(f"❌ {error_msg}")
        
        # Helpful suggestions
        if "symbol" in str(e).lower():
            print("💡 Try running: python src/test_symbols.py to see available symbols")
        elif "price" in str(e).lower():
            print("💡 Check if your price is reasonable compared to current market price")

if __name__ == '__main__':
    place_limit_order()