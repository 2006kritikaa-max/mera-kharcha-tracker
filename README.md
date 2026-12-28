# 💸 Mera Kharcha Tracker

Roz ka kharcha likhne aur Excel me save karne wali Python app.
Monthly budget set karo, saving alag rakho, aur app bata degi is mahine kitna bacha hai aur roz kitna kharch kar sakte ho.

<img width="2880" height="1620" alt="image" src="https://github.com/user-attachments/assets/46f59e74-32af-4b89-b3ed-bfdebb9f9785" />
<img width="2880" height="1620" alt="image" src="https://github.com/user-attachments/assets/8a3fe0c5-3c0d-4cf8-a974-369767ac0a89" />

## ✨ Features

- ➕ Kharcha add karna, category aur note ke saath
- 🗑️ Galat entry select karke delete karna
- 😎 "No Expense" wale din bhi mark karna
- 🎯 Monthly budget aur saving set karna
- 💰 Total kharcha, limit, bache hue paise aur roz ka budget ek saath dekhna
- 📊 Category-wise bar chart dekhna
- 🧾 Aakhri 10 entry ki list
- 📁 Saara data Excel file `kharcha.xlsx` me save hona

## 🛠️ Banaya kis se hai

- Python
- Tkinter (app ki window ke liye)
- Pandas + OpenPyXL (Excel padhne-likhne ke liye)
- Matplotlib (graph ke liye)

## ▶️ Kaise chalaye

1. Python install karo
2. Is repo ko download karo (Code → Download ZIP)
3. Folder me ye command chalao:

```
pip install -r requirements.txt
```

4. Phir app chalao:

```
python app.py
```

Windows par `chalao.bat` par double click karne se bhi app khul jayegi.

## 🔒 Privacy

Tumhara kharcha aur budget tumhare computer par hi rehta hai.
`kharcha.xlsx`, `budget.txt` aur `saving.txt` ko `.gitignore` me dala hai, taaki ye galti se GitHub par upload na ho jayein.

## 🚀 Aage kya add karna hai

- [ ] Purane mahine ka kharcha dekhna
- [ ] Entry edit karna
- [ ] Mahina khatam hone par report
