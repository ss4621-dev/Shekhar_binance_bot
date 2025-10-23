import click
import numpy as np
from config import BinanceConfig, setup_logging
from validation import OrderValidator

logger = setup_logging()

@click.command()
@click.argument('symbol')
@click.argument('side')
@click.argument('total_quantity')
@click.argument('lower_price')
@click.argument('upper_price')
@click.argument('grids')
def place_grid_orders(symbol, side, total_quantity, lower_price, upper_price, grids):
    """
    Place grid orders within a price range
    SYMBOL: Trading pair (e.g., BTCUSDT)
    SIDE: BUY or SELL
    TOTAL_QUANTITY: Total quantity to distribute across grid
    LOWER_PRICE: Lower bound of grid
    UPPER_PRICE: Upper bound of grid  
    GRIDS: Number of grid levels
    """
    try:
        # Validation
        symbol = OrderValidator.validate_symbol(symbol)
        side = OrderValidator.validate_side(side)
        total_quantity = OrderValidator.validate_quantity(total_quantity)
        lower_price = OrderValidator.validate_price(lower_price)
        upper_price = OrderValidator.validate_price(upper_price)
        grids = int(grids)
        
        if lower_price >= upper_price:
            raise ValueError("Upper price must be greater than lower price")
        
        if grids <= 0:
            raise ValueError("Number of grids must be positive")
        
        client = BinanceConfig.get_client()
        
        # Calculate grid prices and quantities
        grid_prices = np.linspace(lower_price, upper_price, grids)
        grid_quantity = total_quantity / grids
        
        logger.info(f"Placing grid orders: {side} {total_quantity} {symbol} from {lower_price} to {upper_price} with {grids} grids")
        
        orders = []
        for i, price in enumerate(grid_prices):
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=grid_quantity,
                price=round(price, 2),  # Round to 2 decimal places
                timeInForce='GTC'
            )
            orders.append(order)
            logger.info(f"Grid order {i+1} placed: {order}")
            print(f"✅ Grid order {i+1} placed @ {price}")
        
        print(f"✅ Grid strategy completed! {len(orders)} orders placed")
        
    except Exception as e:
        error_msg = f"Error placing grid orders: {str(e)}"
        logger.error(error_msg)
        print(f"❌ {error_msg}")

if __name__ == '__main__':
    place_grid_orders()