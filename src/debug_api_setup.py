import os
from dotenv import load_dotenv

load_dotenv()

def check_api_keys():
    print("🔍 Checking API Key Configuration...")
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    print(f"API Key present: {'✅' if api_key else '❌'}")
    print(f"API Secret present: {'✅' if api_secret else '❌'}")
    
    if api_key:
        print(f"API Key starts with: {api_key[:10]}...")
    if api_secret:
        print(f"API Secret starts with: {api_secret[:10]}...")
    
    # Check for common issues
    if api_key and " " in api_key:
        print("❌ WARNING: API Key contains spaces!")
    if api_secret and " " in api_secret:
        print("❌ WARNING: API Secret contains spaces!")
    
    return bool(api_key and api_secret)

if __name__ == "__main__":
    check_api_keys()