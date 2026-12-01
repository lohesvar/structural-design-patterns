
from abc import ABC, abstractmethod


# Common notification interface
class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass


# Email notification
class EmailNotification(Notification):

    def send(self, message):
        print(f"Email Notification: {message}")


# SMS notification
class SMSNotification(Notification):

    def send(self, message):
        print(f"SMS Notification: {message}")


# Push notification
class PushNotification(Notification):

    def send(self, message):
        print(f"Push Notification: {message}")


# Factory class
class NotificationFactory:

    @staticmethod
    def create_notification(notification_type):

        if notification_type == "email":
            return EmailNotification()

        elif notification_type == "sms":
            return SMSNotification()

        elif notification_type == "push":
            return PushNotification()

        else:
            raise ValueError("Invalid notification type")


if __name__ == "__main__":

    email = NotificationFactory.create_notification("email")
    sms = NotificationFactory.create_notification("sms")
    push = NotificationFactory.create_notification("push")

    email.send("Welcome to our application!")
    sms.send("Your verification code is 123456")
    push.send("You have a new notification!")
