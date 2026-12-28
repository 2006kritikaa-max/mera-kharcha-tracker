# 💸 Mera Kharcha Tracker (My Expense Tracker)

A Python desktop app to record daily expenses and save them to Excel.
Set a monthly budget, keep your savings aside, and the app tells you how much is left this month and how much you can spend per day.

<img width="2880" height="1620" alt="image" src="https://github.com/user-attachments/assets/46f59e74-32af-4b89-b3ed-bfdebb9f9785" />
<img width="2880" height="1620" alt="image" src="https://github.com/user-attachments/assets/8a3fe0c5-3c0d-4cf8-a974-369767ac0a89" />

## ✨ Features

- ➕ Add expenses with a category and note
- 🗑️ Select and delete a wrong entry
- 😎 Mark "No Expense" days
- 🎯 Set a monthly budget and savings goal
- 💰 See total spent, limit, money left, and daily budget at a glance
- 📊 View a category-wise bar chart
- 🧾 See your last 10 entries
- 📁 All data is saved to an Excel file, `kharcha.xlsx`

## 🛠️ Built With

- Python
- Tkinter (for the app window)
- Pandas + OpenPyXL (for reading and writing Excel)
- Matplotlib (for the graph)

## ▶️ How to Run

1. Install Python
2. Download this repo (Code → Download ZIP)
3. Run this command in the folder:

```
pip install -r requirements.txt
```

4. Then run the app:

```
python app.py
```

On Windows, you can also double-click `chalao.bat` to open the app.

## 🔒 Privacy

Your expenses and budget stay on your own computer.
`kharcha.xlsx`, `budget.txt`, and `saving.txt` are listed in `.gitignore`, so they are never uploaded to GitHub by mistake.

## 🚀 Future Improvements

- [ ] View expenses from previous months
- [ ] Edit an existing entry
- [ ] Monthly summary report
