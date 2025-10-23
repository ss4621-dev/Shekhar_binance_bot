import click
import time
from datetime import datetime, timedelta
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('total_quantity')
@click.argument('duration_minutes')
@click.argument('slices')
def execute_twap_strategy(symbol, side, total_quantity, duration_minutes, slices):
    """
    Execute TWAP (Time-Weighted Average Price) strategy
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL
    TOTAL_QUANTITY: Total quantity to trade
    DURATION_MINUTES: Total strategy duration in minutes
    SLICES: Number of slices to divide the order
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        total_quantity = OrderValidator.validate_quantity(total_quantity)
        
        duration_minutes = int(duration_minutes)
        slices = int(slices)
        
        if duration_minutes <= 0 or slices <= 0:
            raise ValueError("Duration and slices must be positive integers")
        
        slice_quantity = total_quantity / slices
        interval_seconds = (duration_minutes * 60) / slices
        
        client = BinanceConfig.get_client()
        
        logger.info(f"Starting TWAP strategy: {side} {total_quantity} {symbol} over {duration_minutes} minutes in {slices} slices")
        
        for i in range(slices):
            # Get current market price for market order
            ticker = client.futures_symbol_ticker(symbol=symbol)
            current_price = float(ticker['price'])
            
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=slice_quantity
            )
            
            logger.info(f"TWAP slice {i+1}/{slices} executed: {order}")
            print(f"✅ TWAP slice {i+1}/{slices} executed @ {current_price}")
            
            if i < slices - 1:  # Don't sleep after the last slice
                time.sleep(interval_seconds)
        
        print(f"✅ TWAP strategy completed successfully!")
        
    except Exception as e:
        error_msg = f"Error executing TWAP strategy: {str(e)}"
        logger.error(error_msg)
        print(f"❌ {error_msg}")

if __name__ == '__main__':
    execute_twap_strategy()