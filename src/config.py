import os
from binance.client import Client
from binance.enums import *
import logging
from dotenv import load_dotenv

load_dotenv()

class BinanceConfig:
    API_KEY = os.getenv('BINANCE_API_KEY')
    API_SECRET = os.getenv('BINANCE_API_SECRET')
    TESTNET = True  # Use testnet for development
    
    @classmethod
    def get_client(cls):
        if not cls.API_KEY or not cls.API_SECRET:
            raise ValueError("API Key or Secret not found. Check your .env file")
        
        # Remove any accidental whitespace
        api_key = cls.API_KEY.strip()
        api_secret = cls.API_SECRET.strip()
        
        print(f"🔐 Using API Key: {api_key[:10]}...")
        
        try:
            if cls.TESTNET:
                client = Client(api_key, api_secret, testnet=cls.TESTNET)
                print("🌐 Connected to Binance TESTNET")
            else:
                client = Client(api_key, api_secret)
                print("🌐 Connected to Binance LIVE")
            
            # Test the connection
            client.futures_ping()
            print("✅ API Connection successful!")
            return client
            
        except Exception as e:
            print(f"❌ API Connection failed: {e}")
            raise

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('bot.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)