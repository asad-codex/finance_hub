# 💰 Personal Finance Manager

A command-line **Personal Finance Manager** built in Python, using **Object-Oriented Programming (OOP)** principles and a **MySQL** database for persistent storage. The application allows users to register, log in, track their income and expenses, view analytics, visualize spending patterns, and export their transaction history to CSV.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Architecture Overview](#-architecture-overview)
- [Installation](#-installation)
- [Database Setup](#-database-setup)
- [Usage](#-usage)
- [Menu Options](#-menu-options)
- [Future Improvements](#-future-improvements)
- [License](#-license)

---

## ✨ Features

- **User Authentication** — Secure registration and login system.
- **Income & Expense Tracking** — Add income and expense records tied to the logged-in user.
- **Transaction History** — View all recorded transactions.
- **Analytics** — Calculate total income, total expenses, and current balance.
- **Data Visualization** — Generate a pie chart comparing income vs. expenses using `matplotlib`.
- **CSV Export** — Export transaction history to a `.csv` file for use in Excel or other tools.
- **Session Handling** — Restricts access to core features until the user logs in.

---

## 🛠 Tech Stack

| Category | Technology |
|---|---|
| Language | Python 3 |
| Database | MySQL |
| Visualization | Matplotlib |
| Data Handling | Python `csv` module |
| Paradigm | Object-Oriented Programming (OOP) |

---

## 📁 Project Structure

```
personal-finance-manager/
│
├── main.py                # Entry point — CLI menu and user interaction
├── user.py                # User class — registration & login logic
├── transaction.py         # Transaction class — represents a single record
├── finance_manager.py     # FinanceManager class — handles DB operations for transactions
├── database.py            # Connection - get connection with mysql
└── README.md              # Project documentation
```

---

## 🏗 Architecture Overview

This project follows an **Object-Oriented Programming** design:

- **`User` class** — Handles account registration and login, and interacts with the MySQL database to verify credentials.
- **`Transaction` class** — Represents a single financial record (title, amount, type, category).
- **`FinanceManager` class** — Responsible for storing and retrieving transactions from the database on behalf of a user.
- **`main.py`** — Acts as the application's entry point and driver layer. It presents the menu, collects user input, and delegates all actual logic to the classes above. It does not contain business logic itself — it simply coordinates the objects.

This separation keeps the core logic (classes) independent from the user interface (CLI menu), making the codebase easier to maintain and extend (for example, replacing the CLI with a web interface in the future without touching the core classes).

---

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/personal-finance-manager.git
   cd personal-finance-manager
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## 🗄 Database Setup

1. Make sure MySQL Server is installed and running on your machine.
2. Create a database:

   ```sql
   CREATE DATABASE your_database_name;
   ```

3. Update the MySQL connection details (host, user, password, database name) in the project's database connection code to match your local setup.

3. Create the required tables (`users` and `transactions`) — adjust the schema below to match your actual table definitions:

   ```sql
   CREATE TABLE users (
       id INT AUTO_INCREMENT PRIMARY KEY,
       username VARCHAR(50) UNIQUE NOT NULL,
       password VARCHAR(255) NOT NULL
   );

   CREATE TABLE transactions (
       id INT AUTO_INCREMENT PRIMARY KEY,
       user_id INT NOT NULL,
       title VARCHAR(100) NOT NULL,
       amount DECIMAL(10, 2) NOT NULL,
       type VARCHAR(10) NOT NULL,
       category VARCHAR(50),
       FOREIGN KEY (user_id) REFERENCES users(id)
   );
   ```

---

## ▶️ Usage

Run the application from the project root:

```bash
python main.py
```

You will be presented with a menu-driven interface where you can register, log in, and manage your finances.

---

## 📖 Menu Options

| Option | Action |
|---|---|
| 1 | Register a new account |
| 2 | Log in to an existing account |
| 3 | Add an income record |
| 4 | Add an expense record |
| 5 | View all transactions |
| 6 | View analytics (total income, total expense, balance) |
| 7 | View a pie chart of income vs. expense |
| 8 | Export transactions to a CSV file |
| 9 | Exit the application |

> Note: Options 3–8 require the user to be logged in first.

---

## 🚀 Future Improvements

- [ ] Password hashing (e.g., using `bcrypt`) for secure credential storage
- [ ] Input validation for menu choices (handle non-numeric input gracefully)
- [ ] Edit and delete transaction functionality
- [ ] Filter transactions by date range or category
- [ ] Migrate from CLI to a web-based interface (e.g., Flask or Django)

---

