from config import BinanceConfig, setup_logging

logger = setup_logging()

def test_symbols():
    try:
        client = BinanceConfig.get_client()
        exchange_info = client.futures_exchange_info()
        
        print("Available symbols on Binance Futures:")
        symbols = [symbol['symbol'] for symbol in exchange_info['symbols']]
        
        # Print first 20 symbols
        for i, symbol in enumerate(symbols[:20]):
            print(f"{i+1}. {symbol}")
            
        # Check if BTCUSDT exists
        if 'BTCUSDT' in symbols:
            print("\n✅ BTCUSDT is available!")
        else:
            print("\n❌ BTCUSDT not found!")
            
        return symbols
    except Exception as e:
        logger.error(f"Error fetching symbols: {e}")
        print(f"❌ Error: {e}")
        return []

if __name__ == "__main__":
    test_symbols()