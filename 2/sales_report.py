from abstract_report import AbstractReportGenerator

class SalesReport(AbstractReportGenerator):
    def append_header(self, result):
        result.append("=== SALES REPORT ===\n")

    def fetch_data(self, from_date, to_date):
        return [{"id": 1, "amount": 100}, {"id": 2, "amount": 200}]

    def process_data(self, result, data):
        total = 0
        for s in data:
            result.append(f"{s['id']}: {s['amount']}\n")
            total += s['amount']
        result.append(f"Total: {total}\n")

    def append_footer(self, result):
        pass