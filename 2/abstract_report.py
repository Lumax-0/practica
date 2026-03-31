from abc import ABC, abstractmethod

class AbstractReportGenerator(ABC):
    def __init__(self):
        self.formatter = None
        self.handler = None

    def generate(self, from_date, to_date):
        result = []

        self.append_header(result)
        self.append_period(result, from_date, to_date)

        data = self.fetch_data(from_date, to_date)

        if not data:
            result.append("No data\n")
            return "".join(result)

        self.process_data(result, data)
        self.append_footer(result)

        output = "".join(result)

        if self.formatter:
            output = self.formatter.format(output)

        if self.handler:
            self.handler.handle(output)

        return output

    def append_period(self, result, from_date, to_date):
        result.append(f"Period: {from_date} - {to_date}\n")

    def set_formatter(self, formatter):
        self.formatter = formatter

    def set_handler(self, handler):
        self.handler = handler

    @abstractmethod
    def append_header(self, result): pass

    @abstractmethod
    def fetch_data(self, from_date, to_date): pass

    @abstractmethod
    def process_data(self, result, data): pass

    @abstractmethod
    def append_footer(self, result): pass