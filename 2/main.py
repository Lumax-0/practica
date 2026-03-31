from datetime import datetime
from sales_report import SalesReport
from formatter import HtmlFormatter
from handlers import LoggingHandler, EmailHandler, ArchiveHandler

report = SalesReport()

report.set_formatter(HtmlFormatter())

chain = LoggingHandler()
chain.link_with(EmailHandler()).link_with(ArchiveHandler())

report.set_handler(chain)

result = report.generate(datetime.now(), datetime.now())

print(result)
