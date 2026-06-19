# Markdown Resume Generator

A lightweight, minimal CLI tool built with Python to maintain and compile a professional resume using plain Markdown syntax, automatically exporting it into a polished, print-ready HTML/CSS layout.

## 📸 Preview
![Generated Resume Preview](assets/preview.png)

## 🚀 Features
- **Clean Separation:** Keep content ('resume.md') separate from design ('src/template.css').
- **Print Optimized:** Built-in CSS media queries ensure the output converts cleanly to PDF (Ctrl + P) without layout breaking.
- **Lightweight:** Zero heavy frameworks; relies on Python's native file handling and standard text processing modules.

## 📁 Project Structure
```text
.
├── assets/
│   └── preview.png        # Sample screenshot preview
├── src/
│   ├── generator.py       # Core compiler logic
│   └── template.css       # Print-ready layout styling
├── resume.md              # Input markdown file
├── requirements.txt       # Project dependencies
└── README.md              # Documentation

```

## 🛠️ Installation & Usage Walkthrough

### ⚙️ Prerequisites
Before starting, ensure you have Python 3.10+ installed on your machine. You can check your Python version by running following command:
```bash
python --version
```

### 1️⃣ Step 1: Clone the Repository
Get a local copy of the project on your machine:
```bash
git clone https://github.com/varaddongare-dev/resume-generator.git
cd resume-generator 
![alt text](image.png)
```
### 2️⃣ Step 2: Set Up a Virtual Environment (Optional but Recommended)
To keep your global Python envoirnment clean, you can isolate this project's dependencies:

 Create the virtual envoirnment 
```bash
python -m venv venv
```

Activate it (Windows)
```bash
venv\Scripts\activate
```

 Activate it (Mac/Linux)
```bash
source venv/bin/activate
```

### 3️⃣ Step 3: Install Dependencies
Install the required parsing library using pip:

```bash
pip install -r requirements.txt
```

### 4️⃣ Step 4: Run the Generator Script
Execute the script from the Root Directory to compile your resume:

```bash
python src/generator.py
```

### ⚠️ Troubleshooting
If you get a ModuleNotFoundError: No module named 'markdown' error, make sure your virtual environment is activated or try running:

```bash
python -m pip install markdown
```

### 🔄 How to push the updates to GitHub:
Once you edit and save your `README.md` with these changes, just jump into your terminal and run these commands to update it on GitHub:

```bash
git add README.md
git commit -m "docs: add more detailed installation steps and prerequisites"
git push origin main
```
