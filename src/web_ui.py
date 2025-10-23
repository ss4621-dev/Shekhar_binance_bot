import streamlit as st
import pandas as pd
from datetime import datetime
import sys
import os

# Add parent directory to path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import BinanceConfig, setup_logging
from validation import OrderValidator

# Page configuration
st.set_page_config(
    page_title="Binance Futures Bot",
    page_icon="🚀",
    layout="wide"
)

# Initialize logging
logger = setup_logging()

def init_session_state():
    """Initialize session state variables"""
    if 'client' not in st.session_state:
        try:
            st.session_state.client = BinanceConfig.get_client()
        except Exception as e:
            st.error(f"Failed to initialize client: {e}")

def get_account_info():
    """Get account information"""
    try:
        client = st.session_state.client
        account = client.futures_account()
        return account
    except Exception as e:
        st.error(f"Error fetching account info: {e}")
        return None

def sidebar_menu():
    """Sidebar navigation"""
    st.sidebar.title("🚀 Binance Futures Bot")
    st.sidebar.markdown("---")
    
    menu_options = [
        "📊 Dashboard",
        "🛒 Market Orders", 
        "⚡ Limit Orders",
        "🛑 Stop-Limit Orders",
        "💼 Account Info",
        "📜 Trading Logs"
    ]
    
    choice = st.sidebar.selectbox("Navigation", menu_options)
    return choice

def dashboard():
    """Dashboard view"""
    st.title("📊 Trading Dashboard")
    
    account_info = get_account_info()
    if account_info:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Total Balance", 
                f"${float(account_info['totalWalletBalance']):,.2f}"
            )
        
        with col2:
            st.metric(
                "Available Balance",
                f"${float(account_info['availableBalance']):,.2f}"
            )
        
        with col3:
            # FIXED: Changed 'unRealizedProfit' to 'unrealizedProfit'
            pnl = float(account_info['totalUnrealizedProfit'])
            st.metric("Unrealized P&L", f"${pnl:,.2f}")
    
    # Market data
    st.subheader("Market Data")
    try:
        client = st.session_state.client
        symbols = ['BTCUSDT', 'ETHUSDT', 'ADAUSDT', 'DOTUSDT', 'LINKUSDT']
        
        prices = []
        for symbol in symbols:
            ticker = client.futures_symbol_ticker(symbol=symbol)
            prices.append({
                'Symbol': symbol,
                'Price': f"${float(ticker['price']):,.2f}"
            })
        
        st.dataframe(pd.DataFrame(prices))
    except Exception as e:
        st.error(f"Error fetching market data: {e}")

def market_order_ui():
    """Market order interface"""
    st.title("🛒 Market Order")
    
    with st.form("market_order_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            symbol = st.text_input("Symbol", "BTCUSDT").upper()
            side = st.selectbox("Side", ["BUY", "SELL"])
        
        with col2:
            quantity = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.001)
        
        submitted = st.form_submit_button("Place Market Order")
        
        if submitted:
            try:
                # Validation
                symbol = OrderValidator.validate_symbol(symbol)
                side = OrderValidator.validate_side(side)
                quantity = OrderValidator.validate_quantity(quantity)
                
                # Place order
                client = st.session_state.client
                order = client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='MARKET',
                    quantity=quantity
                )
                
                st.success("✅ Market order placed successfully!")
                st.json(order)
                
            except Exception as e:
                st.error(f"❌ Error placing order: {e}")

def limit_order_ui():
    """Limit order interface"""
    st.title("⚡ Limit Order")
    
    with st.form("limit_order_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            symbol = st.text_input("Symbol", "BTCUSDT").upper()
            side = st.selectbox("Side", ["BUY", "SELL"])
        
        with col2:
            quantity = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.001)
            price = st.number_input("Price", min_value=0.01, value=50000.0, step=100.0)
        
        submitted = st.form_submit_button("Place Limit Order")
        
        if submitted:
            try:
                # Validation
                symbol = OrderValidator.validate_symbol(symbol)
                side = OrderValidator.validate_side(side)
                quantity = OrderValidator.validate_quantity(quantity)
                price = OrderValidator.validate_price(price)
                
                # Place order
                client = st.session_state.client
                order = client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='LIMIT',
                    quantity=quantity,
                    price=str(price),
                    timeInForce='GTC'
                )
                
                st.success("✅ Limit order placed successfully!")
                st.json(order)
                
            except Exception as e:
                st.error(f"❌ Error placing order: {e}")

def stop_limit_order_ui():
    """Stop-limit order interface"""
    st.title("🛑 Stop-Limit Order")
    
    with st.form("stop_limit_order_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            symbol = st.text_input("Symbol", "BTCUSDT").upper()
            side = st.selectbox("Side", ["BUY", "SELL"])
            quantity = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.001)
        
        with col2:
            limit_price = st.number_input("Limit Price", min_value=0.01, value=50000.0, step=100.0)
            stop_price = st.number_input("Stop Price", min_value=0.01, value=49000.0, step=100.0)
        
        submitted = st.form_submit_button("Place Stop-Limit Order")
        
        if submitted:
            try:
                # Validation
                symbol = OrderValidator.validate_symbol(symbol)
                side = OrderValidator.validate_side(side)
                quantity = OrderValidator.validate_quantity(quantity)
                limit_price = OrderValidator.validate_price(limit_price)
                stop_price = OrderValidator.validate_price(stop_price)
                
                # Place order
                client = st.session_state.client
                order = client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='STOP_LOSS_LIMIT',
                    quantity=quantity,
                    price=str(limit_price),
                    stopPrice=str(stop_price),
                    timeInForce='GTC'
                )
                
                st.success("✅ Stop-limit order placed successfully!")
                st.json(order)
                
            except Exception as e:
                st.error(f"❌ Error placing order: {e}")

def account_info_ui():
    """Account information interface"""
    st.title("💼 Account Information")
    
    account_info = get_account_info()
    if account_info:
        # Balance information
        st.subheader("Balances")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Total Wallet Balance",
                f"${float(account_info['totalWalletBalance']):,.2f}"
            )
        
        with col2:
            st.metric(
                "Available Balance", 
                f"${float(account_info['availableBalance']):,.2f}"
            )
        
        with col3:
            # FIXED: Changed 'unRealizedProfit' to 'unrealizedProfit'
            pnl = float(account_info['totalUnrealizedProfit'])
            st.metric("Unrealized P&L", f"${pnl:,.2f}")
        
        # Positions - FIXED with safe key access
        st.subheader("Open Positions")
        positions = [
            p for p in account_info['positions'] 
            if float(p['positionAmt']) != 0
        ]
        
        if positions:
            position_data = []
            for pos in positions:
                # FIXED: Safe key access with .get() method
                position_data.append({
                    'Symbol': pos.get('symbol', 'N/A'),
                    'Position': pos.get('positionAmt', '0'),
                    'Entry Price': f"${float(pos.get('entryPrice', 0)):,.2f}",
                    # FIXED: Changed 'unRealizedProfit' to 'unrealizedProfit'
                    'Unrealized P&L': f"${float(pos.get('unrealizedProfit', 0)):,.2f}",
                    'Leverage': pos.get('leverage', '1')
                })
            
            st.dataframe(pd.DataFrame(position_data))
        else:
            st.info("No open positions")
    else:
        st.error("Unable to fetch account information")

def trading_logs_ui():
    """Trading logs interface"""
    st.title("📜 Trading Logs")
    
    try:
        with open('bot.log', 'r') as f:
            logs = f.readlines()
        
        if logs:
            # Show logs in reverse order (newest first)
            logs.reverse()
            st.text_area("Recent Logs", "\n".join(logs[:50]), height=400)
        else:
            st.info("No logs available yet.")
            
    except FileNotFoundError:
        st.error("Log file not found")

def main():
    """Main application"""
    try:
        init_session_state()
        
        choice = sidebar_menu()
        
        if choice == "📊 Dashboard":
            dashboard()
        elif choice == "🛒 Market Orders":
            market_order_ui()
        elif choice == "⚡ Limit Orders":
            limit_order_ui()
        elif choice == "🛑 Stop-Limit Orders":
            stop_limit_order_ui()
        elif choice == "💼 Account Info":
            account_info_ui()
        elif choice == "📜 Trading Logs":
            trading_logs_ui()
            
    except Exception as e:
        st.error(f"Application error: {e}")
        st.info("Please check your API keys and internet connection")

if __name__ == "__main__":
    main()