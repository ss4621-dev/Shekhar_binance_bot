from config import BinanceConfig, setup_logging

logger = setup_logging()

def test_api_connection():
    try:
        print("🧪 Testing Binance API Connection...")
        
        client = BinanceConfig.get_client()
        
        # Test futures account access
        print("📊 Testing futures account access...")
        account_info = client.futures_account()
        print(f"✅ Account access successful!")
        print(f"   Account balance: {account_info.get('totalWalletBalance', 'N/A')}")
        
        # Test symbol price
        print("💰 Testing symbol price...")
        ticker = client.futures_symbol_ticker(symbol='BTCUSDT')
        print(f"✅ BTCUSDT price: ${float(ticker['price']):,.2f}")
        
        # Test order capabilities
        print("📝 Testing order capabilities...")
        exchange_info = client.futures_exchange_info()
        print(f"✅ Exchange info loaded - {len(exchange_info['symbols'])} symbols available")
        
        print("\n🎉 All API tests passed! Your keys are working correctly.")
        return True
        
    except Exception as e:
        print(f"❌ API Test failed: {e}")
        
        # Provide specific solutions based on error
        if "Signature" in str(e):
            print("\n🔧 SOLUTION: Your API secret is likely incorrect.")
            print("   - Regenerate API keys at: https://testnet.binancefuture.com/")
            print("   - Copy both keys immediately")
            print("   - Update your .env file")
            print("   - Make sure no extra spaces in .env file")
        elif "API key" in str(e):
            print("\n🔧 SOLUTION: Your API key is invalid.")
            print("   - Check if API key is correctly copied")
            print("   - Ensure you're using TestNet keys for TestNet")
        elif "IP" in str(e):
            print("\n🔧 SOLUTION: IP restriction issue.")
            print("   - Remove IP restrictions in Binance API settings")
        else:
            print("\n🔧 SOLUTION: Check your internet connection and try again")
        
        return False

if __name__ == "__main__":
    test_api_connection()