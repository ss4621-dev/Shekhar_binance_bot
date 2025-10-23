import re
from binance.enums import *

class OrderValidator:
    @staticmethod
    def validate_symbol(symbol):
        if not isinstance(symbol, str):
            raise ValueError("Symbol must be a string")
        # More flexible symbol validation - Binance uses formats like BTCUSDT, ETHUSDT, etc.
        if not re.match(r'^[A-Z0-9]{3,20}(USDT|BUSD|BTC)$', symbol.upper()):
            raise ValueError(f"Invalid symbol format: {symbol}. Expected formats: BTCUSDT, ETHUSDT, etc.")
        return symbol.upper()

    @staticmethod
    def validate_quantity(quantity):
        try:
            quantity = float(quantity)
            if quantity <= 0:
                raise ValueError("Quantity must be positive")
            return quantity
        except (ValueError, TypeError):
            raise ValueError("Quantity must be a number")

    @staticmethod
    def validate_price(price):
        try:
            price = float(price)
            if price <= 0:
                raise ValueError("Price must be positive")
            return price
        except (ValueError, TypeError):
            raise ValueError("Price must be a number")

    @staticmethod
    def validate_side(side):
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be 'BUY' or 'SELL'")
        return side.upper()