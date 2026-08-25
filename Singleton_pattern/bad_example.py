class Logger:
    def __init__(self, text_file: str):
        self.text_file = text_file
        self.log_count = 0

    def send_log(self, text: str):
        print(f"Logger is logging {text} into {self.text_file}")
        self.log_count += 1


log1 = Logger("app.log")
log1.send_log("First log message")
print(id(log1))
