
from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.report_agent import ReportAgent


def main():

    print("\nAI Financial Market Research Agent\n")

    company = input("Enter Company Name: ").strip()
    ticker = input("Enter Stock Ticker Symbol: ").strip().upper()

    print("\nStarting research pipeline...\n")

    research_agent = ResearchAgent()
    analysis_agent = AnalysisAgent()
    report_agent = ReportAgent()

    research_data = research_agent.research(ticker, company)

    print("\nRunning AI Analysis...\n")

    analysis = analysis_agent.analyze(research_data)

    report_agent.generate_report(company, analysis)


if __name__ == "__main__":
    main()