
from abc import ABC, abstractmethod


# Observer interface
class Observer(ABC):

    @abstractmethod
    def update(self, message):
        pass


# Concrete observers
class EmailSubscriber(Observer):

    def update(self, message):
        print(f"Email Subscriber received: {message}")


class SMSSubscriber(Observer):

    def update(self, message):
        print(f"SMS Subscriber received: {message}")


class PushSubscriber(Observer):

    def update(self, message):
        print(f"Push Subscriber received: {message}")


# Subject class
class NotificationPublisher:

    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def unsubscribe(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, message):
        for observer in self.observers:
            observer.update(message)


if __name__ == "__main__":

    publisher = NotificationPublisher()

    email = EmailSubscriber()
    sms = SMSSubscriber()
    push = PushSubscriber()

    publisher.subscribe(email)
    publisher.subscribe(sms)
    publisher.subscribe(push)

    publisher.notify("A new update is available!")
