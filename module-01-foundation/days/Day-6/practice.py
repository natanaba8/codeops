# Builds the report
class ReportBuilder:
    def build(self):
        return "Sales Report"

# Saves the report
class ReportSaver:
    def save(self, report):
        print(f"Saving report: {report}")

# Emails the report
class ReportEmailer:
    def email(self, report):
        print(f"Emailing report: {report}")


# Example
builder = ReportBuilder()
report = builder.build()

saver = ReportSaver()
saver.save(report)

emailer = ReportEmailer()
emailer.email(report)