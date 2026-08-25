class Logger:
    __instance = None

    def __new__(cls, file_name: str):
        if cls.__instance == None:
            cls.__instance = super().__new__(cls)
            cls.__instance.file_name = file_name 
            cls.__instance.log_count = 0
            return cls.__instance
        else:
            return cls.__instance

    def log(self, msg):
        print(f"Logging {msg} into {self.text_file}")
        self.log_count += 1

    def get_log_count(self) -> int

        


log1 = Logger("app.log")
print(log1)
log2 = Logger("app.log")
print(log2)
log3 = Logger("app.log")
print(log3)