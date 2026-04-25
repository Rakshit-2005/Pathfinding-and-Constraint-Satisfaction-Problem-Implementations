# 🧩 8-Puzzle Solver - Algorithm Comparison Dashboard

**A Python-based GUI application demonstrating AI search algorithms with interactive visualization**

## 📚 Project Overview

This project implements and compares **4 different search algorithms** to solve the classic 8-puzzle problem:

1. **BFS** - Breadth-First Search (Uninformed)
2. **DFS** - Depth-First Search (Uninformed) 
3. **A\* (Manhattan)** - A* with Manhattan Distance Heuristic (Informed)
4. **A\* (Misplaced)** - A* with Misplaced Tiles Heuristic (Informed)

## 🎯 AI Concepts Covered

### Module 1: Search Strategies
- ✅ **Uninformed Search**: BFS, DFS
- ✅ **Problem Formulation**: State space, goal state, operators
- ✅ **Performance Measures**: Time, space, optimality

### Module 2: Informed (Heuristic) Search
- ✅ **A\* Search Algorithm**: Optimal pathfinding
- ✅ **Heuristic Functions**:
  - Manhattan Distance (admissible & consistent)
  - Misplaced Tiles (admissible)
- ✅ **Algorithm Comparison**: Efficiency analysis

## ✨ Features

### 🎮 Interactive GUI
- Beautiful Tkinter-based interface
- Animated solution visualization
- Real-time algorithm execution
- Adjustable animation speed

### 🧪 Multiple Test Cases
- **Easy** (4 moves) - Quick demonstration
- **Medium** (10 moves) - Moderate complexity
- **Hard** (18 moves) - Algorithm differences visible
- **Very Hard** (24 moves) - Maximum challenge

### 📊 Performance Metrics
- **Steps to Solution**: Path length
- **Nodes Expanded**: Search efficiency
- **Execution Time**: Algorithm speed
- **Side-by-Side Comparison**: All algorithms at once

### 🎨 Visual Elements
- Color-coded tiles with gradient effects
- Step-by-step move animation
- Current algorithm display
- Live statistics update

## 🚀 How to Run

### Prerequisites
- Python 3.7 or higher (includes tkinter by default)
- No additional libraries needed! (Pure Python + Tkinter)

### Running the Application

#### Method 1: Double-click
```
Double-click on puzzle_solver.py
```

#### Method 2: Command Line
```bash
python puzzle_solver.py
```

#### Method 3: From Python IDE
1. Open `puzzle_solver.py` in your IDE
2. Click Run/Execute

## 🎓 How to Use for Evaluation

### Demo Flow (5 minutes)

#### 1. **Introduction (30 seconds)**
*"This is an 8-Puzzle solver that compares uninformed vs informed search algorithms. The 8-puzzle has 9! / 2 = 181,440 possible states."*

#### 2. **Show BFS (1 minute)**
1. Click "Easy (4 moves)"
2. Select "BFS - Breadth First Search"
3. Click "▶ Solve"
4. Watch animation
5. **Point out**: "BFS explores level-by-level, guarantees shortest path"

#### 3. **Show A* with Manhattan (1.5 minutes)**
1. Click "🔄 Reset"
2. Load same "Easy" puzzle
3. Select "A* (Manhattan Distance)"
4. Click "▶ Solve"
5. **Compare**: "Notice fewer nodes expanded! A* uses heuristic to guide search"

#### 4. **Algorithm Comparison (2 minutes)**
1. Click "🔄 Reset"
2. Load "Hard (18 moves)"
3. Click "📊 Compare All"
4. **Show results**: 
   - BFS expands most nodes
   - DFS may not find optimal
   - A* (Manhattan) is most efficient
   - Explain why Manhattan is better

### Explaining the Algorithms

#### BFS (Breadth-First Search)
```
✅ Complete: Always finds solution if exists
✅ Optimal: Finds shortest path
❌ Inefficient: Explores all nodes at each level
Time: O(b^d), Space: O(b^d)
```

#### DFS (Depth-First Search)
```
✅ Memory efficient: O(bd) space
❌ Not optimal: May find longer path
❌ Can get stuck in deep branches
Time: O(b^m), Space: O(bd)
```

#### A* (Manhattan Distance)
```
✅ Optimal: With admissible heuristic
✅ Efficient: Expands fewer nodes
✅ Smart: Uses f(n) = g(n) + h(n)
Manhattan = Sum of distances to goal positions
```

#### A* (Misplaced Tiles)
```
✅ Optimal: Admissible heuristic
⚠️  Less informed than Manhattan
Counts tiles not in goal position
```

## 📖 Technical Details

### State Representation
```python
State = 3x3 matrix
Goal State:
[1, 2, 3]
[4, 5, 6]
[7, 8, 0]  # 0 represents blank
```

### Heuristic Functions

#### Manhattan Distance
```python
For each tile:
  distance = |current_row - goal_row| + |current_col - goal_col|
h(n) = sum of all distances
```

**Example:**
```
Current:        Goal:
[1, 2, 3]      [1, 2, 3]
[4, 0, 6]      [4, 5, 6]
[7, 5, 8]      [7, 8, 0]

Tile 5: (1,2) → (1,1) = distance 1
Tile 8: (2,2) → (2,1) = distance 1  
Tile 0: (1,1) → (2,2) = distance 2
Manhattan = 1 + 1 + 2 = 4
```

#### Misplaced Tiles
```python
h(n) = count of tiles not in goal position
(excluding blank)
```

### Admissibility Proof
Both heuristics are **admissible** (never overestimate):
- Each tile must move at least its Manhattan distance
- Each misplaced tile needs at least 1 move
- Therefore: h(n) ≤ h*(n) (actual cost)

### A* Algorithm
```
f(n) = g(n) + h(n)
where:
  g(n) = cost from start to n
  h(n) = estimated cost from n to goal
  f(n) = total estimated cost
```

## 📊 Expected Results

### Easy Puzzle (4 moves)
| Algorithm | Steps | Nodes Expanded | Time |
|-----------|-------|----------------|------|
| BFS | 4 | ~20 | ~5ms |
| DFS | 4-8 | ~15 | ~3ms |
| A* (Manhattan) | 4 | ~8 | ~2ms |
| A* (Misplaced) | 4 | ~12 | ~3ms |

### Hard Puzzle (18 moves)
| Algorithm | Steps | Nodes Expanded | Time |
|-----------|-------|----------------|------|
| BFS | 18 | ~20,000 | ~500ms |
| DFS | Varies | ~5,000 | ~200ms |
| A* (Manhattan) | 18 | ~200 | ~20ms |
| A* (Misplaced) | 18 | ~1,000 | ~50ms |

**Key Insight**: A* with Manhattan is **100x more efficient** than BFS on hard puzzles!

## 🎤 Presentation Script

### Opening (1 minute)
*"The 8-puzzle is a classic AI problem where we slide tiles to reach a goal state. I've implemented 4 different search algorithms - 2 uninformed (BFS, DFS) and 2 informed (A* variants) - to demonstrate why heuristics matter."*

### Demonstration (3 minutes)
1. Run Easy puzzle with BFS → Show nodes expanded
2. Reset and run with A* (Manhattan) → Compare nodes
3. Run "Compare All" on Hard puzzle → Show dramatic difference

### Explanation (1-2 minutes)
*"BFS explores all possibilities blindly. A* uses a heuristic - Manhattan distance tells us the minimum moves needed. This guides the search toward the goal, expanding 100x fewer nodes. Manhattan is better than Misplaced Tiles because it's more informed about the actual distance."*

## 🎯 Key Learning Outcomes

1. ✅ Understanding search problem formulation
2. ✅ Implementing BFS and DFS algorithms
3. ✅ Understanding heuristic functions
4. ✅ Implementing A* search
5. ✅ Comparing algorithm efficiency
6. ✅ Recognizing when to use informed vs uninformed search

## 🏆 Why This Project Stands Out

✨ **Visual & Interactive** - Watch algorithms work in real-time  
📊 **Comparative Analysis** - Side-by-side performance metrics  
🎨 **Professional GUI** - Clean, modern interface  
📚 **Educational** - Clear demonstration of core AI concepts  
🔢 **Quantifiable Results** - Concrete performance data  
💡 **Easy to Explain** - Everyone understands the 8-puzzle  

## 📝 Sample Evaluation Questions & Answers

**Q: Why is A* better than BFS?**  
A: A* uses a heuristic to guide search toward the goal, while BFS blindly explores all possibilities. This reduces nodes expanded by 10-100x.

**Q: What makes Manhattan distance admissible?**  
A: It never overestimates because each tile must move at least its Manhattan distance to reach the goal position.

**Q: When would you use BFS instead of A*?**  
A: When you don't have a good heuristic, or when the problem is small enough that efficiency doesn't matter. BFS guarantees the shortest path.

**Q: What's the time complexity?**  
A: BFS/DFS: O(b^d) where b=branching factor, d=depth. A*: O(b^d) worst case, but typically much better due to heuristic pruning.

**Q: Why is Manhattan better than Misplaced Tiles?**  
A: Manhattan is more informed - it considers actual distance to move, not just whether a tile is wrong. This provides better guidance.

## 🛠️ Code Structure

```
puzzle_solver.py (500+ lines)
├── PuzzleState class
│   ├── Board representation
│   ├── Move generation
│   └── Goal checking
├── PuzzleSolver class
│   ├── BFS algorithm
│   ├── DFS algorithm
│   ├── A* algorithm
│   ├── Manhattan heuristic
│   └── Misplaced tiles heuristic
└── PuzzleGUI class
    ├── UI setup
    ├── Animation
    ├── Algorithm comparison
    └── Results display
```

## 🎨 Customization Tips

Want to impress more? Easy modifications:
1. **Add more puzzles**: Edit the `self.puzzles` dictionary
2. **Change colors**: Modify color codes in `draw_puzzle()` method
3. **Add sounds**: Import `winsound` for beeps
4. **Add step counter**: Show real-time expansion count during solving

## 📚 References

- **Module 1**: Uninformed Search (BFS, DFS)
- **Module 2**: Informed Search (A*, Heuristics)
- Admissible Heuristics
- Algorithm Complexity Analysis

## 💻 System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.7 or higher
- **GUI**: Tkinter (included with Python)
- **RAM**: 100MB minimum
- **Screen**: 1200x800 minimum resolution recommended

## 🐛 Troubleshooting

**Problem**: "No module named 'tkinter'"  
**Solution**: Reinstall Python with Tk/Tcl support enabled

**Problem**: GUI doesn't appear  
**Solution**: Make sure you're not running headless (need display)

**Problem**: Animation too fast/slow  
**Solution**: Adjust the speed slider in the GUI

## 📄 License

Educational project for AI course evaluation - Free to use and modify

---

## 🎓 Good Luck with Your Evaluation!

**Pro Tips:**
1. Start with Easy puzzle to show smooth animation
2. Use "Compare All" on Hard puzzle for dramatic effect
3. Explain Manhattan distance clearly - it's the key insight
4. Show the numbers: "A* expanded only 200 nodes vs BFS's 20,000!"

**Most Important:** Practice the demo once before evaluation so you can explain confidently! 🌟

---

*Created for AI Course Evaluation - November 2025*  
*Demonstrates: Search Algorithms, Heuristics, Algorithm Analysis*
