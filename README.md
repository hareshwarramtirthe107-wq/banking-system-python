# Simple Console Banking & Transaction System

A lightweight, terminal-based banking application built in Python. This project simulates core banking operations including deposits, withdrawals with automatic fee calculations, real-time balance tracking, and a dynamic mini-statement generator formatted into clean visual tables.

This project demonstrates clean Python programming practices, proper handling of date/time objects, data manipulation using `pandas`, and visual data layout via `tabulate`.

---

## 🚀 Features

*   **Secure Balance Inquiries:** Instantly check current account balances.
*   **Smart Deposits:** Credit funds to the account and automatically generate unique transaction tracking IDs.
*   **Fee-Calculated Withdrawals:** Processes a standard 0.5% transaction fee on withdrawals with smart validation checking to prevent account overdrafts.
*   **Formatted Mini Statements:** Generates a clean, scannable tabular transaction history directly in the terminal leveraging the power of `pandas` and `tabulate`.
*   **Robust Input Handling:** Safe error catch loops prevent the script from crashing due to unexpected text strings or invalid integers.

---

## 🛠️ Tech Stack & Concepts Used

*   **Language:** Python 3.x
*   **Data Analysis:** `pandas` (for converting structured transactions logs into structured data frames)
*   **CLI Layouts:** `tabulate` (for rendering data frames into grid-based command-line tables)
*   **Core Modules:** `datetime` (for transactional timestamp generation)

---

## 📦 Installation & Setup

Follow these simple steps to set up and run the application locally on your machine.

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
cd YOUR_REPOSITORY_NAME


2. Install Dependencies
Make sure you have pandas and tabulate installed. You can install them all at once using the project's requirements.txt:

Bash
pip install -r requirements.txt


3. Run the Application
Bash
python banking_system.py


💡 Usage Example
Upon running the application, you will be greeted with an intuitive terminal interface:

Plaintext
=== BANKING SYSTEM MENU ===
1. Deposit
2. Withdraw
3. Check Balance
4. Print Mini Statement
5. Exit
Enter your choice (1-5): 
Generated Mini Statement View:
When selecting option 4, your transactions are processed and displayed cleanly like this:

Plaintext
--- MINI STATEMENT ---
+----------+---------------+------------+----------+-------------------+------------------+
|   Amount | Transaction   | Date       | Time     |   Transaction fee | Transaction ID   |
+==========+===============+============+==========+===================+==================+
|   500    | Deposit       | 2026-05-25 | 18:15:22 |                 0 | TXN1500          |
+----------+---------------+------------+----------+-------------------+------------------+
|   100    | Withdraw      | 2026-05-25 | 18:17:49 |               0.5 | TXN20            |
+----------+---------------+------------+----------+-------------------+------------------+
📄 Future Enhancements
Planned features for upcoming versions of this portfolio project:

Persistent Storage: Integrating df.to_csv() to permanently save transaction history between app sessions.

User Authentication: Implementing a secure PIN/Password login screen for separate user profiles.

Data Visualizations: Generating graphical monthly expenditure charts using matplotlib.

✒️ Author
Hareshwar Ramtirthe - hareshwarramtirthe107-wq

Role: Aspiring Python Developer / Software Engineer