# MetaCode - Secure Exam File System

MetaCode is a **secure file packaging and evaluation system** designed for handling student exam submissions with encryption and AI-powered evaluation.  
It introduces a custom file format **`.mcd` (MetaCode Document)** to store **student details, exam metadata, problem statement, and code submissions** in a fully encrypted form.  

This project is especially useful for **academic institutions and coding exams** looking for secure data handling and evaluation workflows.

---

## 🚀 Features

### 🎨 Clean & Modern UI
- Built using **CustomTkinter** for a sleek, modern, and user-friendly interface.
- Supports **Light/Dark Theme Toggle** for better accessibility.
- Organized frames and layouts for easy navigation between packaging and evaluation sections.

---

### 🔒 Security & Encryption
- Implements **AES-based encryption with Fernet (Cryptography Library)**.
- Every `.mcd` file is stored as **fully encrypted binary data** – ensuring that student data and code cannot be tampered with.
- Encryption keys are securely stored in a local **SQLite database** (`db_helper` manages keys).
- Only valid keys allow decryption of `.mcd` files, preventing unauthorized access.

---

### 📂 Custom File Format - `.mcd`
- MetaCode introduces a proprietary file system (`.mcd`) to store:
  - 👤 Student Name  
  - 🆔 Roll Number  
  - 📝 Exam Name  
  - ❓ Problem Statement  
  - 💻 Submitted Code  
  - 🌐 Programming Language (auto-detected from file extension)  

- Files can be easily **saved and reopened securely**.  
- Prevents direct editing or leakage of sensitive exam-related data.

---

### 🤖 AI-Powered Code Evaluation
- Integrated with **Google Gemini API** (`gemini-2.0-flash`) for AI-based evaluation.  
- On loading a `.mcd` file, examiners can:
  - View **problem statement & student code**.
  - Ask Gemini to **evaluate the correctness** of the code **within 100 words**.
  - Receive **marks out of 10** with concise feedback.  
- Works only with **internet connectivity check** (built-in safeguard).

---

### 📋 Additional Functionalities
- **Code File Uploads**: Supports multiple programming languages (`.py`, `.java`, `.cpp`, `.c`, `.js`, `.php`).
- **Clipboard Integration**: Copy student code with one click.
- **Traffic Light System** for status:
  - 🔴 **Error**
  - 🟡 **In Progress**
  - 🟢 **Success**
- **Clear Data Button** to reset the evaluation workspace.
- **Error Handling** for missing inputs, file reading issues, or decryption failures.

---

## 🛠️ Tech Stack

- **Python 3.x**
- **CustomTkinter** – Modern UI Framework
- **Pillow (PIL)** – Image handling
- **Cryptography (Fernet)** – Data Encryption/Decryption
- **SQLite (via `db_helper`)** – Key Management Database
- **Google Gemini API** – AI-Powered Evaluation
- **Tkinter** – File Dialogs
- **Pyperclip** – Clipboard integration

---

## 📷 UI Overview
- **Student Data Packager Panel** – Upload code, enter student info, save as `.mcd`.
- **Evaluator Panel** – Open `.mcd`, view student info & problem, AI evaluation, error logs.
- **Theme Changer** – Toggle between dark and light mode.
- **Traffic Light Indicator** – Visual representation of operation status.

---

## 🔑 API Key Setup

To use the **Gemini-powered evaluation**, you need your own API key.

👉 Get your Gemini API key from:  
[https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

Save it inside a file named: `gemini_api.key` 
in the root directory of the project.  
MetaCode will automatically read this file at runtime.

⚠️ **Do not share your API key publicly.**

---

## 📌 Usage

### 1️⃣ Packaging Student Data
1. Upload a code file (`.py`, `.cpp`, `.java`, etc.).
2. Enter student details & exam information.
3. Write the **problem statement**.
4. Save the package as a **secure `.mcd` file**.

### 2️⃣ Evaluating a Submission
1. Upload an `.mcd` file.
2. View decrypted student details, problem statement, and code.
3. Click **Ask Gemini** to receive AI evaluation.
4. Copy student code or clear workspace if needed.

---

## 🎯 Why MetaCode?
- ✅ **Secure storage & transfer** of student submissions.  
- ✅ **Prevents code plagiarism & tampering**.  
- ✅ **Clean, professional UI** with theme support.  
- ✅ **Custom file format (.mcd)** for academic and fintech-grade security.  
- ✅ **AI evaluation support** for faster grading.  

---

## ⚠️ Security Notes
- `.mcd` files are **encrypted** and cannot be read without the correct key from the database.
- Keep your **Gemini API Key** (`gemini_api.key`) private.
- Ensure **SQLite database (`db_helper`)** is secure since it manages encryption keys.

---

## 🏆 Conclusion
MetaCode provides a **secure, reliable, and modern system** for handling exam submissions.  
With its **clean UI, encrypted file storage, and AI evaluation**, it bridges the gap between **academic integrity** and **fintech-grade security systems**.

---

📌 Developed with ❤️ in Python