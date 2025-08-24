# data_processors.py
def extract_insider_trades(filings):
    """
    Take SEC filings JSON and extract relevant insider trading info.
    Returns a list of dictionaries with keys: date, insider, transaction_type, amount
    """
    trades = []

    # Use 'filings' key from corrected SEC API
    for filing in filings.get("filings", []):
        # Some filings may not have transactions, so use get with empty list
        for transaction in filing.get("transactions", []):
            trades.append({
                "date": filing.get("filedAt") or filing.get("reportDate"),
                "insider": filing.get("reportingOwner", {}).get("reportingOwnerId", {}).get("rptOwnerName") 
                           or filing.get("reportingOwner", {}).get("name"),
                "transaction_type": transaction.get("transactionCode"),
                "amount": transaction.get("transactionShares", {}).get("value")
            })

    return trades

