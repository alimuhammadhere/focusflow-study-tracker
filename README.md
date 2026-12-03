[README.md](https://github.com/user-attachments/files/35796115/README.md)
# FocusFlow — Student Study & GPA Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![University](https://img.shields.io/badge/SZABIST-Islamabad-8A2BE2)

A lightweight, zero-dependency command-line productivity and academic tracker built for university students. Track your courses, calculate your semester GPA, and log focused study sessions right from your terminal.

---

## Author

- **Name:** Ali Muhammad
- **University:** SZABIST, Islamabad

---

## Features

- **Course & Grade Management:** Add courses with credit hours and letter grades.
- **Instant GPA Calculator:** Automatically computes your weighted semester GPA on a 4.0 scale.
- **Study Session Logger:** Log study hours per subject and view your total focus time.
- **Persistent Local Storage:** Saves all your data cleanly in a local `data.json` file.
- **Zero External Dependencies:** Runs on standard Python 3.8+.

---

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/focusflow-study-tracker.git
cd focusflow-study-tracker
```

### Usage

Run the interactive CLI:

```bash
python main.py
```

### Running Tests

```bash
python -m unittest discover -s tests
```

---

## Project Structure

```text
focusflow-study-tracker/
├── main.py            # Main CLI application
├── tests/
│   └── test_main.py   # Unit tests for GPA & session logic
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

---

## License

This project is open-source and available under the [MIT License](LICENSE).
