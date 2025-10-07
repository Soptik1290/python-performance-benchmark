# 🧠 Python Performance Benchmark

A simple CPU benchmark tool that compares **Python performance across different versions** (e.g. Python 2.7, 3.8, 3.10, 3.12).

---

## 🔍 What it does
- Measures how long it takes to calculate prime numbers.
- Runs the test on **a single core** and **all CPU cores**.
- Displays Python version and total time.
- Works in both **Python 2 and 3**.

---

## 🧩 Project structure
```
python-performance-benchmark/
├── benchmark.py        # main script
├── README.md           # project description
└── requirements.txt    # dependencies (none)
```

---

## ⚙️ How to use

1. Clone this repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/python-performance-benchmark.git
   cd python-performance-benchmark
   ```

2. Run the benchmark using different Python versions:
   ```bash
   python2 benchmark.py
   python3.8 benchmark.py
   python3.10 benchmark.py
   python3.12 benchmark.py
   ```

3. Compare the output times for each version.

---

## 🧪 Example output
```
=== Python Performance Benchmark ===
Python version: 3.12.1
CPU cores detected: 8
------------------------------------
🔹 Running single-core test...
🔹 Running multi-core test...

=== Results ===
Single-core time: 9.85 s
Multi-core time:  2.41 s
Speed-up:         4.08x faster on multiple cores
Primes found:     17984
```

---

## 🏁 Notes
- This is a **simple synthetic benchmark**, meant to compare interpreter performance.
- It’s not an accurate measure of total CPU power.
- Ideal for testing how much faster Python has become between versions.

---

## 📜 License
MIT License © 2025
