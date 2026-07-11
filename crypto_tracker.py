import requests
import time

class CryptoTracker:
    def __init__(self):
        # Using free public API endpoint
        self.api_url = "https://coingecko.com"

    def get_live_prices(self):
        params = {
            'ids': 'bitcoin,ethereum,cardano,solana',
            'vs_currencies': 'usd,inr'
        }
        try:
            response = requests.get(self.api_url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"❌ Failed to fetch data. Status Code: {response.status_code}")
                return None
        except Exception as e:
            print(f"❌ Network Error: {str(e)}")
            return None

def main():
    tracker = CryptoTracker()
    
    print("\n" + "="*45)
    print("      LIVE CRYPTO PRICE TRACKER TOOL      ")
    print("="*45)
    
    # Custom Alert Setup
    try:
        alert_price = float(input("Enter Bitcoin (BTC) alert price threshold (USD): $"))
    except ValueError:
        print("❌ Invalid input! Defaulting alert to $60,000.")
        alert_price = 60000.0

    print("\n🔄 Fetching real-time market data every 10 seconds... (Press Ctrl+C to stop)")
    
    try:
        while True:
            data = tracker.get_live_prices()
            if data:
                btc_usd = data['bitcoin']['usd']
                btc_inr = data['bitcoin']['inr']
                eth_usd = data['ethereum']['usd']
                sol_usd = data['solana']['usd']
                
                print("\n" + "-"*40)
                print(f"⏰ Live Market Update:")
                print(f"🪙 Bitcoin  (BTC) : ${btc_usd:,.2f}  |  ₹{btc_inr:,.2f}")
                print(f"🪙 Ethereum (ETH) : ${eth_usd:,.2f}")
                print(f"🪙 Solana   (SOL) : ${sol_usd:,.2f}")
                print("-"*40)
                
                # Check for Alert Condition
                if btc_usd >= alert_price:
                    print(f"🚨 ALERT! Bitcoin has crossed your target price of ${alert_price:,.2f}! Current: ${btc_usd:,.2f}")
                
            time.sleep(10)  # Wait for 10 seconds before next live update
            
    except KeyboardInterrupt:
        print("\n\n👋 Tracker stopped successfully. Have a nice day!")

if __name__ == "__main__":
    main()
