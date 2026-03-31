class ReportFormatter:
    def format(self, text):
        return text

class TextFormatter(ReportFormatter):
    pass

class CsvFormatter(ReportFormatter):
    def format(self, text):
        return text.replace(":", ",")

class HtmlFormatter(ReportFormatter):
    def format(self, text):
        return f"<html><body><pre>{text}</pre></body></html>"