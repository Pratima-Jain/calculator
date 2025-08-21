
# 📟 Advanced Calculator (Full Stack)


An advanced **full-stack calculator** web application built with **HTML, CSS, JavaScript (frontend)** and **Flask (backend)**.  
It allows users to perform mathematical operations, view calculation history, and clear history — all with a simple, responsive interface.  

---

## 🚀 Features
- ✅ Perform simple and advanced calculations (`+`, `-`, `*`, `/`, `math.sqrt()`, etc.)
- ✅ Supports **multiple expressions at once** (comma-separated inputs)
- ✅ **History tracking** (stores previous calculations)
- ✅ **Clear history** with a single click
- ✅ Error handling (invalid expressions, divide by zero)
- ✅ Full-stack integration (Frontend + Flask Backend)

---

## 🛠️ Tech Stack
### **Frontend**
- HTML5, CSS3
- JavaScript (localStorage for temporary history)

### **Backend**
- Python (Flask Framework)
- Flask-CORS
- Math library
- File-based storage (`history_data.txt`)

---

## 📂 Project Structure
```

advanced-calculator/
│
├── frontend/
│   ├── index.html
│   ├── app.css
│   └── logo.png
│
├── backend/
│   ├── app.py
│   └── history\_data.txt
│
└── README.md

````

---

## ⚡ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/advanced-calculator.git
cd advanced-calculator
````

### 2️⃣ Backend Setup (Flask API)

```bash
cd backend
pip install flask flask-cors
python app.py
```

Server will start at:
👉 `http://127.0.0.1:5000`

### 3️⃣ Frontend Setup

Simply open the **index.html** file in a browser.
(Or serve it using a live server if using VS Code).

---

## 🔗 API Endpoints

| Method | Endpoint     | Description               | Example                   |
| ------ | ------------ | ------------------------- | ------------------------- |
| POST   | `/calculate` | Evaluate expression       | `{ "expression": "2+2" }` |
| GET    | `/history`   | Get calculation history   | —                         |
| POST   | `/clear`     | Clear calculation history | —                         |

---

## 🧪 Usage

1. Enter an expression (e.g., `2+2`, `math.sqrt(25)`).
2. Press **Enter** or click **Calculate**.
3. Click **Show History** to view previous results.
4. Use **Clear History** button to reset records.

---

## 🔮 Future Improvements

* 🔐 User authentication (personal history per user)
* 🗄️ Database integration (MongoDB / MySQL)
* 🧮 Scientific calculator UI with more functions
* 🌙 Dark/Light mode toggle
* ☁️ Deploy on **Heroku/Render (backend)** + **Netlify/Vercel (frontend)**

---

## 👩‍💻 Author

* **Pratima Jain** – *Aspiring Web Developer* 💻✨
  🔗 [LinkedIn](www.linkedin.com/in/pratimajain06) | 🐙 [GitHub](https://github.com/Pratima-Jain)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

```
