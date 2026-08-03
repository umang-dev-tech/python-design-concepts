from abc import abstractmethod

class NotificationChannel:
    @abstractmethod
    def send(self, message):
        pass
