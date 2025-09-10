# CodeAlpha-PythonProgramming-task-3
this is my intership task no 2.


# ⚙️ Task Automation with Python Scripts

This project demonstrates **Python task automation** using small scripts with `os`, `shutil`, `re`, and `requests`. It provides a simple **menu-based CLI program** that allows the user to:

1. **Move all `.jpg` files** from one folder to another.
2. **Extract all email addresses** from a `.txt` file and save them to a new file.
3. **Scrape the title of a webpage** and save it to a text file.

---

## 🚀 Features

* **Move JPG files**: Organize all `.jpg` files into a destination folder automatically.
* **Extract emails**: Scan a `.txt` file for valid email addresses using regex and save them to `emails.txt`.
* **Scrape webpage title**: Fetch the title of any given webpage using `requests` and regex, then save it to `web_title.txt`.

---

## 🛠️ Requirements

* Python 3.8+
* Modules:

  * `os` (built-in)
  * `shutil` (built-in)
  * `re` (built-in)
  * `requests`

Install external dependency:

```bash
pip install requests
```

---

## ▶️ How to Run

1. Save the script as **`task_automation.py`**.
2. Open a terminal or command prompt in the project folder.
3. Run:

   ```bash
   python task_automation.py
   ```
4. Choose from the menu options:

   * `1` → Move JPG files
   * `2` → Extract emails
   * `3` → Scrape webpage title
   * `4` → Exit

---

## 📂 Example Usage

**Option 1 – Move JPG files**

* Input: `C:/Users/YourName/Desktop/source` and `C:/Users/YourName/Desktop/images`
* Output: All `.jpg` files moved to `images/`

**Option 2 – Extract emails**

* Input: `sample.txt`
* Output: `emails.txt` containing all found emails

**Option 3 – Scrape webpage title**

* Input: `https://www.python.org`
* Output: `web_title.txt` containing `Welcome to Python.org`

---

## 📌 Git Setup

To put this on GitHub:

```bash
git init
git add task_automation.py README.md
git commit -m "Add task automation script"
```

Then create a GitHub repo and push your code:

```bash
git branch -M main
git remote add origin https://github.com/username/task-automation.git
git push -u origin main
```

---

## ✅ Key Concepts Used

* **os** → Directory and file handling
* **shutil** → Moving files
* **re** → Regular expressions (emails, HTML title)
* **requests** → HTTP request to fetch webpage content
* **File Handling** → Reading & writing files

---

## 📖 License

This project is free to use for learning and educational purposes.
