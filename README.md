# Structural Design Patterns in Python

A simple **Notification Management System** demonstrating three fundamental structural and creational/behavioral design patterns using Python.

## Design Patterns Implemented

### 1. Singleton Pattern
- Ensures that only one instance of the `AppConfig` class is created.
- Maintains a shared application configuration.

### 2. Factory Pattern
- Creates notification objects without exposing their creation logic.
- Supports Email, SMS, and Push notifications.

### 3. Observer Pattern
- Establishes a one-to-many dependency between a publisher and its subscribers.
- Automatically notifies subscribed users when a new notification is published.

## Project Structure

```text
structural-design-patterns/
├── .gitignore
├── README.md
├── main.py
├── singleton.py
├── factory.py
└── observer.py
```

## Requirements

- Python 3.10 or later
- No external dependencies

## How to Run

Clone the repository and navigate into the project directory.

Run the integrated application:

```bash
python main.py
```

Run individual pattern demonstrations:

```bash
python singleton.py
python factory.py
python observer.py
```

## Technologies Used

- Python
- Object-Oriented Programming
- Design Patterns

## Author

**Lohesvar R S**

GitHub: [@lohesvar](https://github.com/lohesvar)