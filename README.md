# ✕ ○ Tic Tac Toe — NumPy & Streamlit

A classic two-player **Tic Tac Toe** game powered by **NumPy** matrix operations. This repository contains two implementations of the exact same core game engine:

1. **Command-Line Interface (`ticTacTo.py`)** — A lightweight, terminal-based version built purely with Python and NumPy.
2. **Web Application (`app.py`)** — A modern, interactive web UI built with Streamlit on top of the NumPy game logic.

---

## ✨ Features

* **Pure NumPy Game Engine:** Uses a $3 \times 3$ integer array (`0` for empty, `1` for `X`, `-1` for `O`) to manage the game state.
* **Vectorized Win Detection:** Evaluates rows, columns, and diagonals using `np.sum()`, `np.trace()`, and `np.fliplr()` instead of nested loops.
* **Dual Interfaces:** Play directly in your terminal or launch a styled browser interface with live turn indicators, move counters, and winning-line highlights.
* **Input Validation:** Handles out-of-bounds coordinates, non-numeric inputs, and occupied cells gracefully.

---

## 📂 Project Structure

```text
├── ticTacTo.py      # Terminal / CLI version (NumPy)
├── app.py           # Interactive web app (NumPy + Streamlit)
└── README.md        # Project documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

Make sure you have Python 3.8+ installed, then install the required dependencies:

```bash
pip install numpy streamlit
```

*(Note: If you only want to run the terminal version, you only need `numpy`.)*

### 2. Running the Terminal Version (`ticTacTo.py`)

Run the script directly in your terminal:

```bash
python ticTacTo.py
```

Enter row and column coordinates (`0`, `1`, or `2`) when prompted to place your mark.

### 3. Running the Streamlit Web App (`app.py`)

Launch the interactive web interface in your browser:

```bash
streamlit run app.py
```

---

## 🧠 How the NumPy Logic Works

Instead of checking 8 separate `if/else` conditions manually, the board state is represented as a $3 \times 3$ NumPy matrix:

* **Empty cell:** `0`
* **Player X:** `1`
* **Player O:** `-1`

Because `X` is `1` and `O` is `-1`, any line summing to **`3`** means **Player X wins**, and any line summing to **`-3`** means **Player O wins**:

* **Rows & Columns:** Checked simultaneously using `np.sum(board, axis=1)` and `np.sum(board, axis=0)`.
* **Main Diagonal:** Checked using `np.trace(board)`.
* **Anti-Diagonal:** Checked by flipping the board horizontally with `np.trace(np.fliplr(board))`.
* **Draw Condition:** Checked via `not np.any(board == 0)` (or `not 0 in board`) when no winner is found.

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
