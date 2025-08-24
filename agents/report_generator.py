import json, os, csv

class ReportGenerator:
    def generate_reports(self, data):
        os.makedirs('reports', exist_ok=True)
        
        # JSON
        with open('reports/insider_trades_report.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        # CSV
        with open('reports/insider_trades_report.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            # Remove Sentiment column
            writer.writerow(['Company', 'Insider', 'Form_Type', 'Filing_Date'])
            trades = data.get('analysis', {}).get('trades', [])
            for trade in trades:
                writer.writerow([
                    trade.get('company', ''),
                    trade.get('insider', ''),
                    trade.get('form_type', ''),
                    trade.get('filing_date', '')
                ])
        print(f"[REPORT] Generated reports for {data.get('analysis', {}).get('total_trades', 0)} trades")








