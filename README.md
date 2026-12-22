# Student data validator

[**Launch interactive workbench**](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=yaml) · [Original code](https://github.com/Smriti2303/Python-YAML-Project/tree/main) · [Portfolio](https://smriti2303.github.io/smriti-portfolio/)

## What it does

Validate a constrained YAML-style list, filter GPA, and export matching rows.

**Scope:** Browser-based sample workspace. Changes are local to the active session; no production system is connected.

## Visual preview

[![Actual tested application interface](https://raw.githubusercontent.com/Smriti2303/smriti-portfolio/main/demos/lab/screenshots/yaml.jpg)](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=yaml)

Screenshot captured by the portfolio browser test workflow. Select it to launch the workbench.

## Run locally

No installation is needed for the browser workbench. From the repository root, run:

```bash
python -m http.server 8080
```

Open `http://localhost:8080/workbench/`. Reset sample restores the original fixtures. Toggle Theme to switch light/dark appearance. CSV exports neutralize spreadsheet formula prefixes.

```bash
node --test workbench/test.cjs
```

The tests cover shared data-processing functions. Responsive, interactive checks run in the [portfolio repository](https://github.com/Smriti2303/smriti-portfolio/actions).

## Python CLI

`pip install -r requirements.txt`, then `python app.py --minimum 3.5 --output matching.csv`. The existing students.yaml is retained; the CLI validates schema and numeric GPA and uses a path relative to the source by default.

## Original project documentation (archive)

# 🚀 Python YAML Student Filter Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg) ![YAML](https://img.shields.io/badge/YAML-✔-yellow)

### 📌 A simple project to **read, filter, and display student data from a YAML file using Python**.

---

## 📖 **Overview**
This project demonstrates how to use **Python and PyYAML** to read structured data from a YAML file and filter students based on specific conditions.

---

## 🛠 **Technologies Used**
- 🐍 Python (v3.8+)
- 📄 YAML
- 📦 PyYAML Library

---

## 📂 **Project Structure**
```
📁 Python-YAML-Project
│-- 📄 students.yaml    # Contains student data
│-- 📄 app.py           # Python script to read YAML data
│-- 📄 README.md        # Project documentation
│-- 📄 repository.pdf   # PDF documentation of the project
```

---

## ⚙️ **Installation & Setup**
1️⃣ **Clone the Repository**  
```sh
git clone https://github.com/Smriti2303/Python-YAML-Project.git
cd Python-YAML-Project
```

2️⃣ **Install Dependencies**  
```sh
pip install pyyaml
```

3️⃣ **Run the Script**  
```sh
python app.py
```

---

## 📑 **YAML Data Format**
```yaml
students:
  - name: Alice
    age: 21
    major: Computer Science
    gpa: 3.8
  - name: Bob
    age: 22
    major: Mathematics
    gpa: 3.2
```

---

## 🏆 **Features**
✅ Reads structured student data from a YAML file.  
✅ Filters students based on predefined criteria.  
✅ Displays results in a well-structured format.  

---

## 📝 **Example Output**
```
📢 All Students:
🔹 Name: Alice, Age: 21, Major: Computer Science, GPA: 3.8
🔹 Name: Bob, Age: 22, Major: Mathematics, GPA: 3.2

🎯 Filtered Students (GPA > 3.5):
🔹 Name: Alice, Age: 21, Major: Computer Science, GPA: 3.8
```

---

## 🌟 **Contributing**
Feel free to fork this repository, improve the project, and create pull requests.

---

## 📜 **License**
📝 This project is **MIT Licensed** – free to use and modify.

---

## 📬 **Connect With Me**
[![GitHub](https://img.shields.io/badge/GitHub-Profile-informational?style=for-the-badge&logo=github)](https://github.com/Smriti2303)  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Profile-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/smriti-mahajan-a22315256/)

---


## Interactive acceptance walkthrough

[Open the live workbench](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=yaml) · [Run the portfolio's live QA checks](https://smriti2303.github.io/smriti-portfolio/qa/index.html)

Validate student records, filter by valid GPA thresholds and clear old results when an input changes.

The browser workbench uses synthetic data and simulates the listed workflows; it does not connect to production services or perform real transactions. Run `node --test workbench/test.cjs` to verify the shared local data-processing engine.
