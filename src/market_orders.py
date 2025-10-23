import click
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('quantity')
def place_market_order(symbol, side, quantity):
    """
    Place a market order on Binance Futures
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL
    QUANTITY: Order quantity
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        quantity = OrderValidator.validate_quantity(quantity)
        
        client = BinanceConfig.get_client()
        
        logger.info(f"Placing market order: {side} {quantity} {symbol}")
        
        # Get current price for logging
        ticker = client.futures_symbol_ticker(symbol=symbol)
        current_price = float(ticker['price'])
        print(f"📊 Current {symbol} price: ${current_price:,.2f}")
        
        # Place the order
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        
        logger.info(f"Market order executed: {order}")
        print(f"✅ Market order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        print(f"Side: {order['side']}")
        print(f"Quantity: {order['origQty']}")
        print(f"Status: {order['status']}")
        
    except Exception as e:
        error_msg = f"Error placing market order: {str(e)}"
        logger.error(error_msg, exc_info=True)  # This will include full traceback
        print(f"❌ {error_msg}")
        
        # Provide helpful suggestions
        if "symbol" in str(e).lower():
            print("💡 Try running: python src/test_symbols.py to see available symbols")
        elif "balance" in str(e).lower():
            print("💡 Check your TestNet balance at: https://testnet.binancefuture.com/")

if __name__ == '__main__':
    place_market_order()