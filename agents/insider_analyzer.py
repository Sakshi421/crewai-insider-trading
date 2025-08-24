# agents/insider_analyzer.py

class InsiderAnalyzer:
    def analyze(self, filings):
        trades = []
        for filing in filings:
            trades.append({
                'company': filing.get('companyName', ''),
                'insider': filing.get('reportingOwner', {}).get('reportingOwnerId', {}).get('rptOwnerName', ''),
                'form_type': filing.get('formType', ''),
                'filing_date': filing.get('filedAt', '')
            })
        return {
            'total_trades': len(trades),
            'trades': trades,
            'companies': list(set(t['company'] for t in trades)),
            'summary': f'Analyzed {len(trades)} insider trades'
        }


