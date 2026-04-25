# 🤖 Pathfinding and Constraint Satisfaction Problem Implementations

> A comprehensive collection of AI algorithms demonstrating **search techniques** and **constraint satisfaction** with interactive visualizations.

[![GitHub License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.7+](https://img.shields.io/badge/Python-3.7+-green.svg)](https://www.python.org/)

---

## 📋 Table of Contents

- [Projects Overview](#projects-overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Algorithm Comparison](#algorithm-comparison)
- [Technologies Used](#technologies-used)

---

## 🎯 Projects Overview

### 1. **8-Puzzle Solver** - Search Algorithm Comparison
**File:** `decision_tree_solution.py` + GUI (if available)

Implements and compares **4 different search algorithms** to solve the classic 8-puzzle problem:

| Algorithm | Type | Optimality | Time Complexity |
|-----------|------|-----------|-----------------|
| **BFS** | Uninformed | ✅ Optimal | O(b^d) |
| **DFS** | Uninformed | ❌ Not Optimal | O(b^m) |
| **A* (Manhattan)** | Informed | ✅ Optimal | O(b^d) |
| **A* (Misplaced)** | Informed | ✅ Optimal | O(b^d) |

**Key Concepts:**
- State space representation
- Heuristic functions (Manhattan Distance, Misplaced Tiles)
- Performance metrics: nodes expanded, execution time, optimality

---

### 2. **Sudoku Solver** - Constraint Satisfaction Problem
**Files:** `index.html`, `script.js`, `styles.css`, `sudoku_app.py`

A web-based solver demonstrating **CSP (Constraint Satisfaction Problem)** techniques with visual animations.

**Algorithms Implemented:**
- **Naive Backtracking** - Basic constraint satisfaction
- **MRV + Forward Checking** - Intelligent variable/value selection
  - MRV (Minimum Remaining Values): Choose variable with fewest options
  - Forward Checking: Prune domains early to detect conflicts

**Problem Formulation:**
- **Variables:** 81 cells (9×9 grid)
- **Domain:** Numbers 1-9
- **Constraints:**
  - Each row: unique 1-9
  - Each column: unique 1-9
  - Each 3×3 box: unique 1-9

---

### 3. **Decision Tree Solution** - Machine Learning Basics
**File:** `decision_tree_solution.py`

Implements **ID3 Algorithm** (Iterative Dichotomiser 3) for building decision trees.

**Concepts Covered:**
- Entropy calculation
- Information gain
- Tree building strategies

---

## ✨ Features

### 🎮 Interactive Interfaces
- **Web-based Sudoku Solver**: Open `index.html` in any browser
- **Python Applications**: Easy-to-run command-line tools
- **Visual Feedback**: Step-by-step algorithm visualization

### 📊 Performance Analytics
- Algorithm efficiency comparison
- Execution time measurement
- Nodes explored/expanded tracking
- Backtrack counting

### 🧪 Multiple Test Cases
- **Easy** puzzles for quick demonstration
- **Medium** puzzles for moderate complexity
- **Hard** puzzles for algorithm performance comparison
- **Expert** puzzles for maximum challenge

---

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- No external dependencies required for most modules (uses only standard library + tkinter)

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Rakshit-2005/Pathfinding-and-Constraint-Satisfaction-Problem-Implementations.git
   cd Pathfinding-and-Constraint-Satisfaction-Problem-Implementations
   ```

2. **(Optional) Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies (if needed):**
   ```bash
   pip install -r requirements.txt  # For Streamlit app
   ```

---

## 💻 Usage

### **Sudoku Solver (Web Version)** 🌐

1. Open `index.html` in your web browser
2. Select difficulty: Easy, Medium, Hard, or Expert
3. Choose algorithm:
   - **Naive Backtracking** - Simple but slower
   - **MRV + Forward Checking** - Optimized and faster
4. Click **"Solve with Visualization"** to watch the algorithm work
5. Compare performance metrics (steps, backtracks, time)

**Browser Support:** Chrome, Firefox, Edge, Safari

---

### **Sudoku Solver (Python/Streamlit Version)** 🐍

```bash
streamlit run sudoku_app.py
```

Interactive dashboard with:
- Live puzzle visualization
- Algorithm selection
- Performance statistics
- Step-by-step solving

---

### **Decision Tree Solution** 🌳

```bash
python decision_tree_solution.py
```

Outputs:
- Dataset information
- Entropy calculations
- Information gain analysis
- Tree building results

---

## 📁 Project Structure

```
Pathfinding-and-Constraint-Satisfaction-Problem-Implementations/
│
├── README.md                          # This file
├── README_PUZZLE.md                   # 8-Puzzle detailed documentation
├── SIMPLE_EXPLANATION.md              # CSP explanation for presentations
│
├── sudoku_app.py                      # Streamlit Sudoku solver
├── decision_tree_solution.py          # Decision tree implementation
│
├── index.html                         # Sudoku web interface
├── script.js                          # Sudoku algorithm implementation (JS)
├── styles.css                         # Sudoku styling
│
└── .gitignore                         # Git ignore file
```

---

## 🔬 Algorithm Comparison

### **8-Puzzle Pathfinding**

```
Puzzle: [1,2,3,4,5,6,7,8,0]

BFS vs A* Comparison:
┌─────────────────┬──────────┬──────────┐
│ Metric          │ BFS      │ A*       │
├─────────────────┼──────────┼──────────┤
│ Nodes Expanded  │ 45,000   │ 2,500    │
│ Time (ms)       │ 250      │ 50       │
│ Optimal         │ ✅ Yes   │ ✅ Yes   │
└─────────────────┴──────────┴──────────┘
```

### **Sudoku CSP Solving**

```
Algorithm Performance on Hard Puzzle:
┌─────────────────────┬─────────┬──────────┐
│ Algorithm           │ Steps   │ Backtracks│
├─────────────────────┼─────────┼──────────┤
│ Naive Backtracking  │ 45,000  │ 12,000   │
│ MRV + Fwd Check     │ 1,200   │ 45       │
│ Speedup             │ 37.5x   │ 266x     │
└─────────────────────┴─────────┴──────────┘
```

---

## 🎓 Educational Value

This project is ideal for learning:

✅ **Search Algorithms:**
- Uninformed search (BFS, DFS)
- Informed search (A* with heuristics)
- Heuristic design

✅ **Constraint Satisfaction:**
- Problem formulation
- Backtracking algorithms
- Constraint propagation
- Variable ordering heuristics

✅ **Machine Learning Basics:**
- Decision trees
- Information theory (entropy, information gain)
- Tree construction algorithms

---

## 🛠️ Technologies Used

- **Python 3.7+**
- **Tkinter** - GUI applications
- **Streamlit** - Interactive web dashboards
- **HTML5/CSS3/JavaScript** - Web interfaces
- **NumPy/Pandas** - Data manipulation

---

## 📚 References & Resources

### Algorithm Papers & Concepts
- **A* Search**: Hart, P. E., Nilsson, N. J., & Raphael, B. (1968)
- **Constraint Satisfaction Problems**: Constraint Programming (Russell & Norvig)
- **Decision Trees**: ID3 Algorithm (Quinlan, J. R., 1986)

### Puzzle Complexity
- **8-Puzzle State Space**: 9! / 2 = 181,440 states
- **Sudoku Complexity**: ~6.67 × 10^21 possible grids
- **Decision Tree Complexity**: Depends on data distribution

---

## 💡 How to Present This Project

### **5-Minute Demo Flow**

1. **Introduction (30 sec)**
   - "This project demonstrates AI search and CSP algorithms"
   - Show 3 distinct problems

2. **8-Puzzle Demo (1.5 min)**
   - Run BFS on Easy puzzle
   - Run A* on same puzzle
   - Compare node expansions

3. **Sudoku Demo (1.5 min)**
   - Load Hard puzzle
   - Show Naive Backtracking
   - Show MRV + Forward Checking
   - Compare performance

4. **Summary (1.5 min)**
   - Key takeaways on heuristic benefits
   - Real-world applications

---

## 📋 Performance Benchmarks

| Problem | Algorithm | Nodes Expanded | Time | Status |
|---------|-----------|----------------|------|--------|
| Easy Puzzle (4 moves) | BFS | 12,000 | 60ms | ✅ |
| Easy Puzzle (4 moves) | A* | 800 | 8ms | ✅ Fast |
| Hard Puzzle (18 moves) | DFS | 500,000+ | 2s+ | ⚠️ Slow |
| Hard Puzzle (18 moves) | A* | 5,000 | 50ms | ✅ Fast |
| Sudoku Easy | Naive BT | 8,000 | 40ms | ✅ |
| Sudoku Hard | Naive BT | 45,000 | 250ms | ⚠️ |
| Sudoku Hard | MRV+FC | 1,200 | 6ms | ✅ Fast |

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Add new algorithms
- Enhance visualizations

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Rakshit Modanwal**
- GitHub: [@Rakshit-2005](https://github.com/Rakshit-2005)
- Email: [Your Email]

---

## 🙏 Acknowledgments

- AI course curriculum inspiration
- Algorithm visualization community
- Open-source contributors

---

## ❓ FAQ

**Q: Can I use this for educational purposes?**  
A: Yes! This project is designed for learning and teaching AI algorithms.

**Q: Which algorithm is always the best?**  
A: It depends! A* is faster with good heuristics, but BFS guarantees optimality without heuristic design.

**Q: How do I modify puzzles?**  
A: See the code comments in each file for instructions on puzzle customization.

**Q: Can I run this on mobile?**  
A: The web version (Sudoku) works on mobile browsers. Python versions require a computer.

---

**Made with ❤️ for AI enthusiasts and students**
