# ATM Cash Dispenser

**Microproject 6 | UCEST105 – Algorithmic Thinking with Python**
MEA Engineering College, Perinthalmanna | B.Tech CSE, Semester S1 (2024 Scheme)
Repository: `ATM_CashDispenser_<RollNumber>`

---

## 1. Project Title

**ATM Cash Dispenser**: a console program that dispenses a withdrawal amount using the fewest possible notes.

---

## 2. Problem Statement

A campus ATM has a limited set of note denominations: **Rs. 500, Rs. 200 and Rs. 100**. A student requests a withdrawal, and the ATM must dispense the amount using as few notes as possible, following a **largest-denomination-first** rule.

The program must:

- Accept a withdrawal amount and the available denominations (in descending order).
- Display the number of notes of each denomination and the total number of notes.
- Report clearly when the amount **cannot be dispensed exactly** with the available denominations.
- Reject invalid input (zero, negative amounts, letters, amounts greater than the balance).

For simulation, the program also provides a simple menu to check balance, deposit money and withdraw money.

---

## 3. Selected Strategy and Justification

**Primary strategy: Heuristics**
**Secondary approach: Greedy**

At every step the program picks the **largest note that does not exceed the remaining amount**, then continues with the reduced amount.

**Why this strategy fits**

- The largest-note-first rule is a practical shortcut that aims to reduce the number of notes at each step, without checking every possible combination.
- It is fast and simple: one pass over the denominations list is enough.
- For the denominations Rs. 500, 200 and 100, the rule gives the minimum number of notes.

---

## 4. Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.x | Programming language |
| VS Code | Code editor |
| Git and GitHub | Version control and hosting |
| venv | Virtual environment |

**No external libraries are used.** Only the Python standard library features allowed by the syllabus (variables, `input`/`print`, `if/elif/else`, loops, dictionaries, lists, functions).

---

## 5. Execution Steps

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ATM_CashDispenser_<RollNumber>.git
cd ATM_CashDispenser_<RollNumber>

# 2. Create a virtual environment
python3 -m venv venv

# 3. Activate it
source venv/bin/activate          # Linux / macOS
venv\Scripts\activate             # Windows

# 4. Run the program
python atm.py
```

**Menu options**

```
1.Check Bank Balance
2.Add amount
3.Withdraw Money
4.Exit
```

Add some money first (option 2), then withdraw (option 3).

---

## 6. Sample Input / Output

### Normal case: amount = 1300 (denominations = [500, 200, 100])

```
Enter your choice : 3
Enter amount to withdraw: 1300
Dispensed notes:
2 notes of Rs. 500
1 notes of Rs. 200
1 notes of Rs. 100
Total notes = 4
Your new account balance is => 3700
```

### Exact payment not possible: amount = 150

```
Enter your choice : 3
Enter amount to withdraw: 150
Exact payment is not possible with the available denominations.
Your new account balance is => 3700
```

The balance stays unchanged.

### Invalid case: amount = -500

```
Enter your choice : 3
Enter amount to withdraw: -500
Amount must be greater than zero.
Your new account balance is => 3700
```

### Insufficient balance

```
Enter your choice : 3
Enter amount to withdraw: 5000
Insufficient balance. Please add funds to your account.
```

---

## 7. Screenshots

| Description | Screenshot |
|-------------|-----------|
| Menu and deposit | `./screenshots/menu_deposit.png` |
| Withdraw 1300 (normal case) | `./screenshots/withdraw_1300.png` |
| Withdraw 150 (not possible) | `./screenshots/withdraw_150.png` |
| Withdraw -500 (invalid) | `./screenshots/withdraw_negative.png` |
| GitHub repository homepage | `./screenshots/github_home.png` |
| Commit history | `./screenshots/commit_history.png` |

![Menu and deposit](./screenshots/menu_deposit.png)
![Withdraw 1300](./screenshots/withdraw_1300.png)
![Withdraw 150](./screenshots/withdraw_150.png)
![Withdraw -500](./screenshots/withdraw_negative.png)

---

## 8. Conclusion

**What was achieved**

- A working ATM simulator that dispenses cash using the largest-denomination-first heuristic.
- Correct handling of exact amounts (e.g. 1300), amounts that cannot be formed (e.g. 150), and invalid inputs (zero, negative, non-numeric).
- Balance is updated only when the withdrawal succeeds.

**Limitation**

The greedy rule is **not always optimal** for every set of denominations. Example: denominations `[4, 3, 1]` and amount `6`.

- Greedy gives 4 + 1 + 1 = **3 notes**
- Optimal answer is 3 + 3 = **2 notes**

It can also fail to find an exact payment that exists. For `[5, 3]` and amount `9`, greedy reports "not possible", but 3 + 3 + 3 works.

**Possible improvement**

Use **dynamic programming** (the coin-change approach) to always find the minimum number of notes for any set of denominations.