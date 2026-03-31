class ReportHandler:
    def __init__(self):
        self.next = None

    def link_with(self, next_handler):
        self.next = next_handler
        return next_handler

    def handle(self, report):
        self.process(report)
        if self.next:
            self.next.handle(report)

    def process(self, report):
        pass

class LoggingHandler(ReportHandler):
    def process(self, report):
        print("Log: report generated")

class EmailHandler(ReportHandler):
    def process(self, report):
        print("Email sent")

class ArchiveHandler(ReportHandler):
    def process(self, report):
        print("Archived")