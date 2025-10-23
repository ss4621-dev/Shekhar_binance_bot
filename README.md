### 🚀 Binance Futures Trading Bot

A comprehensive CLI-based trading bot for Binance USDT-M Futures with multiple order types, robust logging, validation, and user-friendly interfaces.

### ✨ Features

### 📊 Core Orders

Market Orders - Instant execution at current market price
Limit Orders - Execute at specified price or better

### 🚀 Advanced Orders (Bonus)

Stop-Limit Orders - Trigger limit orders when stop price is hit
OCO Orders - One-Cancels-Other (take-profit + stop-loss)
TWAP Strategy - Time-Weighted Average Price execution
Grid Orders - Automated buy-low/sell-high within price range

### 🛡️ Safety & Validation

Comprehensive input validation
Error handling with detailed logging
TestNet support for safe development
API key security best practices

### 🎯 User Interfaces

Web UI - Streamlit-based web dashboard

### 📁 Project Structure

```bash

[project_root]/
├── src/
│   ├── market_orders.py          # Market order logic
│   ├── limit_orders.py           # Limit order logic
│   ├── cli_menu.py               # Interactive CLI menu
│   ├── web_ui.py                 # Streamlit web interface
│   ├── tui_interface.py          # Curses terminal UI
│   ├── config.py                 # Configuration and client setup
│   ├── validation.py             # Input validation system
│   ├── test_connection.py        # API connection testing
│   ├── test_symbols.py           # Symbol availability check
│   └── advanced/                 # Advanced order strategies
│       ├── stop_limit.py         # Stop-limit orders
│       ├── oco.py                # OCO orders
│       ├── twap.py               # TWAP strategy
│       └── grid_orders.py        # Grid trading
├── bot.log                       # Application logs
├── report.pdf                    # Analysis and documentation
├── requirements.txt              # Python dependencies
├── .env                          # API keys (create this)
└── README.md                     # This file
```

### 🚀 Quick Start

### 1. Prerequisites

Python 3.8+
Binance Account (TestNet recommended for development)

### 2. Installation

```bash
# Clone or download the project
cd shekhar_binance_bot

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. API Configuration

### Get Binance TestNet API Keys:

1. Visit: https://testnet.binancefuture.com/
2. Register/Login with GitHub
3. Go to API Management
4. Create new API key
5. Copy both API Key and Secret immediately


### Configure Environment:

Create .env file in project root:
```bash
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_here
```

⚠️ Security Note: Never commit .env file to version control!

### 4. Test Configuration

```bash
# Test API connection
python src/test_connection.py

# Check available symbols
python src/test_symbols.py
```

### 🎮 Usage Method

### Web UI Dashboard
```bash
# Install streamlit if not already installed
pip install streamlit

# Launch web interface
streamlit run src/web_ui.py
```

### Features:

Real-time dashboard
Form-based order placement
Account metrics
Market data
Trading logs

### 📊 Order Types Explained

### 🛒 Market Orders

Instant execution at best available price
No price guarantee
Lowest latency


### ⚡ Limit Orders

Execute at specified price or better
Price control
May not fill if market doesn't reach price

### 🛑 Stop-Limit Orders

Triggers a limit order when stop price is hit
Combines stop loss with limit order control
Example: Buy if price rises above $51,000 with limit at $51,100

### 🔄 OCO Orders (One-Cancels-Other)

Places take-profit and stop-loss simultaneously
When one executes, the other cancels
Risk management tool

### ⏰ TWAP Strategy

Splits large orders into smaller chunks over time
Reduces market impact
Achieves time-weighted average price

### 📈 Grid Orders

Places multiple limit orders within a price range
Automated buying low and selling high
Range-bound trading strategy

### 🔧 Troubleshooting


### Common Issues & Solutions

### "Signature for this request is not valid"

Regenerate API keys
Check for spaces in .env file
Verify TestNet vs Live environment

### "Invalid symbol"

Run ```bash python src/test_symbols.py```  to see available symbols
Use uppercase (BTCUSDT, not btcusdt)

### "Insufficient balance"

Deposit test funds in TestNet wallet
Visit: https://testnet.binancefuture.com/

### API Connection Issues

```bash
# Test connection
python src/test_connection.py

# Debug API setup
python src/debug_api_setup.py
```

### Logs and Monitoring

All activities are logged to ```bash bot.log``` with timestamps:
```bash
# View logs in real-time
tail -f bot.log

# Or use the built-in log viewer
# In CLI Menu: Option 8
# In Web UI: Trading Logs section
```







