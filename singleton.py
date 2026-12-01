
class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating AppConfig instance...")
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):
        if not hasattr(self, "initialized"):
            self.app_name = "Notification Management System"
            self.version = "1.0.0"
            self.initialized = True

    def display_config(self):
        print(f"Application: {self.app_name}")
        print(f"Version: {self.version}")


if __name__ == "__main__":
    config1 = AppConfig()
    config2 = AppConfig()

    print("Are both instances identical?", config1 is config2)
    config1.display_config()
