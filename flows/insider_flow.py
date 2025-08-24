# flows/insider_flow.py
from crewai.flow.flow import Flow, start
from tools.sec_api_tool import SECDataCollector
from agents.insider_analyzer import InsiderAnalyzer
from agents.report_generator import ReportGenerator
import json

class InsiderTradingFlow(Flow):

    @start()
    def run_pipeline(self):
        # Step 1: Collect filings (API or sample)
        collector = SECDataCollector()
        filings_data = collector.collect_filings()
        if not filings_data:
            print("[INFO] Falling back to sample data...")
            with open('sample_data/input-creators.json') as f:
                filings_data = json.load(f)

        # Step 2: Analyze insider trades
        analyzer = InsiderAnalyzer()
        analysis_result = analyzer.analyze(filings_data)

        # Step 3: Generate reports (no sentiment)
        reporter = ReportGenerator()
        reporter.generate_reports({"analysis": analysis_result})

        print("[DONE] Process complete")














