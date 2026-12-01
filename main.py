
from singleton import AppConfig
from factory import NotificationFactory
from observer import (
    NotificationPublisher,
    EmailSubscriber,
    SMSSubscriber,
    PushSubscriber
)


def main():

    # Singleton: Get application configuration
    config = AppConfig()
    config.display_config()

    print("\n--- Notification Management System ---")

    # Observer: Register subscribers
    publisher = NotificationPublisher()

    publisher.subscribe(EmailSubscriber())
    publisher.subscribe(SMSSubscriber())
    publisher.subscribe(PushSubscriber())

    # Factory: Create notification objects
    notification_type = "email"

    notification = NotificationFactory.create_notification(
        notification_type
    )

    message = "Welcome to our Notification Management System!"

    # Send through selected notification type
    notification.send(message)

    # Observer: Notify all subscribers
    print("\n--- Broadcasting Notification ---")
    publisher.notify(message)


if __name__ == "__main__":
    main()
