from abstract_report import AbstractReportGenerator
from datetime import datetime

class InventoryReport(AbstractReportGenerator):
    def append_header(self, result):
        result.append("=== INVENTORY REPORT ===\n")

    def fetch_data(self, from_date, to_date):
        return [{"name": "Item1", "stock": 10}]

    def process_data(self, result, data):
        for i in data:
            result.append(f"{i['name']}: {i['stock']} units\n")

    def append_footer(self, result):
        result.append(f"Generated at: {datetime.now()}\n")