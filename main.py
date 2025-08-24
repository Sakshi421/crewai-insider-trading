# main.py
from flows.insider_flow import InsiderTradingFlow

if __name__ == "__main__":
    print("Starting SEC data collection...")
    flow = InsiderTradingFlow()
    flow.run_pipeline()  # uses @start() inside flow




