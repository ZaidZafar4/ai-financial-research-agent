import os


class ReportAgent:

    def generate_report(self, company_name: str, analysis: str):

        base_dir = os.path.dirname(os.path.dirname(__file__))
        output_dir = os.path.join(base_dir, "output")

        os.makedirs(output_dir, exist_ok=True)

        filename = os.path.join(
            output_dir,
            f"{company_name.lower()}_analysis.md"
        )

        report = f"""
# {company_name} Investment Analysis

{analysis}
"""

        with open(filename, "w", encoding="utf-8") as f:
            f.write(report)

        print(f"\nReport saved to: {filename}")