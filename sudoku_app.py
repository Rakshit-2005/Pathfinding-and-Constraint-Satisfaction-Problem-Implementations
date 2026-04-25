"""
Sudoku Solver - Streamlit Application
Demonstrates CSP with Backtracking, Constraint Propagation, and MRV
"""

import streamlit as st
import time
import copy

# Page configuration
st.set_page_config(
    page_title="Sudoku Solver - CSP",
    page_icon="🧩",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .sudoku-row {
        display: flex;
        gap: 0px;
    }
    .sudoku-cell {
        width: 50px;
        height: 50px;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        border: 1px solid #999;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .thick-right {
        border-right: 3px solid #333 !important;
    }
    .thick-bottom {
        border-bottom: 3px solid #333 !important;
    }
    .original {
        background-color: #e3f2fd !important;
        color: #1976d2 !important;
    }
    .solved {
        background-color: #c8e6c9 !important;
        color: #2e7d32 !important;
    }
    .trying {
        background-color: #fff9c4 !important;
        color: #f57f17 !important;
    }
    .backtrack {
        background-color: #ffe0b2 !important;
        color: #e65100 !important;
    }
    </style>
""", unsafe_allow_html=True)


class SudokuSolver:
    """Sudoku solver with different CSP algorithms"""
    
    def __init__(self, visualize=False, callback=None):
        self.steps = 0
        self.backtracks = 0
        self.visualize = visualize
        self.callback = callback
        self.delay = 0.01  # 10ms delay for visualization
    
    def is_valid(self, board, row, col, num):
        """Check if number is valid in position"""
        # Check row
        if num in board[row]:
            return False
        
        # Check column
        if num in [board[i][col] for i in range(9)]:
            return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if board[i][j] == num:
                    return False
        
        return True
    
    def find_empty(self, board):
        """Find empty cell (0)"""
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return (i, j)
        return None
    
    def get_possible_values(self, board, row, col):
        """Get possible values for a cell (Constraint Propagation)"""
        if board[row][col] != 0:
            return []
        
        possible = set(range(1, 10))
        
        # Remove values from row
        possible -= set(board[row])
        
        # Remove values from column
        possible -= set(board[i][col] for i in range(9))
        
        # Remove values from 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                possible.discard(board[i][j])
        
        return list(possible)
    
    def find_mrv_cell(self, board):
        """Find cell with Minimum Remaining Values"""
        min_count = 10
        best_cell = None
        
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    possible = self.get_possible_values(board, i, j)
                    if len(possible) < min_count:
                        min_count = len(possible)
                        best_cell = (i, j)
        
        return best_cell
    
    def solve_backtracking(self, board):
        """Naive Backtracking"""
        empty = self.find_empty(board)
        if not empty:
            return True
        
        row, col = empty
        
        for num in range(1, 10):
            self.steps += 1
            
            if self.is_valid(board, row, col, num):
                board[row][col] = num
                
                if self.visualize and self.callback:
                    self.callback(board, (row, col), "trying")
                    time.sleep(self.delay)
                
                if self.solve_backtracking(board):
                    return True
                
                # Backtrack
                self.backtracks += 1
                if self.visualize and self.callback:
                    self.callback(board, (row, col), "backtrack")
                    time.sleep(self.delay)
                board[row][col] = 0
        
        return False
    
    def solve_constraint_propagation(self, board):
        """Constraint Propagation"""
        empty = self.find_empty(board)
        if not empty:
            return True
        
        row, col = empty
        possible_values = self.get_possible_values(board, row, col)
        
        for num in possible_values:
            self.steps += 1
            board[row][col] = num
            
            if self.visualize and self.callback:
                self.callback(board, (row, col), "trying")
                time.sleep(self.delay)
            
            if self.solve_constraint_propagation(board):
                return True
            
            # Backtrack
            self.backtracks += 1
            if self.visualize and self.callback:
                self.callback(board, (row, col), "backtrack")
                time.sleep(self.delay)
            board[row][col] = 0
        
        return False
    
    def solve_mrv(self, board):
        """MRV + Forward Checking"""
        cell = self.find_mrv_cell(board)
        if not cell:
            return True
        
        row, col = cell
        possible_values = self.get_possible_values(board, row, col)
        
        if not possible_values:
            return False
        
        for num in possible_values:
            self.steps += 1
            board[row][col] = num
            
            if self.visualize and self.callback:
                self.callback(board, (row, col), "trying")
                time.sleep(self.delay)
            
            if self.solve_mrv(board):
                return True
            
            # Backtrack
            self.backtracks += 1
            if self.visualize and self.callback:
                self.callback(board, (row, col), "backtrack")
                time.sleep(self.delay)
            board[row][col] = 0
        
        return False


def render_sudoku_grid(board, original_board, current_cell=None, state="normal"):
    """Render Sudoku grid using Streamlit with proper borders"""
    
    # Create HTML table for proper grid
    html = '<table style="border-collapse:collapse;margin:auto;">'
    
    for i in range(9):
        html += '<tr>'
        for j in range(9):
            value = board[i][j]
            is_original = original_board[i][j] != 0
            
            # Determine cell style
            border_style = 'border:1px solid #999;'
            
            # Thick borders for 3x3 boxes
            if j in [2, 5]:
                border_style += 'border-right:3px solid #333;'
            if i in [2, 5]:
                border_style += 'border-bottom:3px solid #333;'
            if j == 8:
                border_style += 'border-right:3px solid #333;'
            if i == 8:
                border_style += 'border-bottom:3px solid #333;'
            if j == 0:
                border_style += 'border-left:3px solid #333;'
            if i == 0:
                border_style += 'border-top:3px solid #333;'
            
            # Cell color
            if current_cell and current_cell == (i, j):
                if state == "trying":
                    bg_color = '#fff9c4'
                    text_color = '#f57f17'
                elif state == "backtrack":
                    bg_color = '#ffe0b2'
                    text_color = '#e65100'
                else:
                    bg_color = '#c8e6c9'
                    text_color = '#2e7d32'
            elif is_original:
                bg_color = '#e3f2fd'
                text_color = '#1976d2'
            elif value != 0:
                bg_color = '#c8e6c9'
                text_color = '#2e7d32'
            else:
                bg_color = '#ffffff'
                text_color = '#000000'
            
            cell_style = f'width:50px;height:50px;text-align:center;font-size:24px;font-weight:bold;background:{bg_color};color:{text_color};{border_style}'
            
            display_value = value if value != 0 else ''
            html += f'<td style="{cell_style}">{display_value}</td>'
        
        html += '</tr>'
    
    html += '</table>'
    
    st.markdown(html, unsafe_allow_html=True)


def main():
    # Title
    st.markdown("<h1 style='text-align:center;color:white;'>🧩 Sudoku Solver - CSP Demonstration</h1>", 
                unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:white;opacity:0.9;'>Constraint Satisfaction Problem with Backtracking, MRV & Forward Checking</p>",
                unsafe_allow_html=True)
    
    # Initialize session state
    if 'current_board' not in st.session_state:
        st.session_state.current_board = [[0]*9 for _ in range(9)]
    if 'original_board' not in st.session_state:
        st.session_state.original_board = [[0]*9 for _ in range(9)]
    if 'solving' not in st.session_state:
        st.session_state.solving = False
    if 'viz_cell' not in st.session_state:
        st.session_state.viz_cell = None
    if 'viz_state' not in st.session_state:
        st.session_state.viz_state = "normal"
    
    # Sample puzzles
    puzzles = {
        "Easy": [
            [5,3,0,0,7,0,0,0,0],
            [6,0,0,1,9,5,0,0,0],
            [0,9,8,0,0,0,0,6,0],
            [8,0,0,0,6,0,0,0,3],
            [4,0,0,8,0,3,0,0,1],
            [7,0,0,0,2,0,0,0,6],
            [0,6,0,0,0,0,2,8,0],
            [0,0,0,4,1,9,0,0,5],
            [0,0,0,0,8,0,0,7,9]
        ],
        "Medium": [
            [0,0,0,6,0,0,4,0,0],
            [7,0,0,0,0,3,6,0,0],
            [0,0,0,0,9,1,0,8,0],
            [0,0,0,0,0,0,0,0,0],
            [0,5,0,1,8,0,0,0,3],
            [0,0,0,3,0,6,0,4,5],
            [0,4,0,2,0,0,0,6,0],
            [9,0,3,0,0,0,0,0,0],
            [0,2,0,0,0,0,1,0,0]
        ],
        "Hard": [
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,3,0,8,5],
            [0,0,1,0,2,0,0,0,0],
            [0,0,0,5,0,7,0,0,0],
            [0,0,4,0,0,0,1,0,0],
            [0,9,0,0,0,0,0,0,0],
            [5,0,0,0,0,0,0,7,3],
            [0,0,2,0,1,0,0,0,0],
            [0,0,0,0,4,0,0,0,9]
        ]
    }
    
    # Sidebar
    st.sidebar.header("🎮 Control Panel")
    
    st.sidebar.subheader("📋 Select Puzzle")
    selected_puzzle = st.sidebar.selectbox("Difficulty:", list(puzzles.keys()))
    
    if st.sidebar.button("📥 Load Puzzle", use_container_width=True):
        st.session_state.current_board = [row[:] for row in puzzles[selected_puzzle]]
        st.session_state.original_board = [row[:] for row in puzzles[selected_puzzle]]
        st.success(f"Loaded {selected_puzzle} puzzle!")
        st.rerun()
    
    st.sidebar.markdown("---")
    
    st.sidebar.subheader("🤖 Algorithm")
    algorithm = st.sidebar.radio(
        "Choose:",
        ["Naive Backtracking", "Constraint Propagation", "MRV + Forward Checking"]
    )
    
    st.sidebar.markdown("---")
    
    # Algorithm info
    st.sidebar.subheader("ℹ️ Algorithm Info")
    if algorithm == "Naive Backtracking":
        st.sidebar.info("Tries 1-9 sequentially. Simple but slower.")
    elif algorithm == "Constraint Propagation":
        st.sidebar.info("Only tries valid values. Reduces search space.")
    else:
        st.sidebar.info("MRV: Chooses cell with fewest options. Most efficient!")
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<div style='background:white;padding:20px;border-radius:15px;'>", 
                   unsafe_allow_html=True)
        st.subheader("Sudoku Grid")
        
        # Grid placeholder for visualization updates
        grid_placeholder = st.empty()
        
        with grid_placeholder.container():
            render_sudoku_grid(
                st.session_state.current_board, 
                st.session_state.original_board,
                st.session_state.viz_cell,
                st.session_state.viz_state
            )
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div style='background:white;padding:20px;border-radius:15px;'>", 
                   unsafe_allow_html=True)
        st.subheader("Actions")
        
        # Solve button
        if st.button("▶️ Solve (Fast)", use_container_width=True, type="primary"):
            with st.spinner("Solving..."):
                solver = SudokuSolver(visualize=False)
                board_copy = [row[:] for row in st.session_state.current_board]
                
                start_time = time.time()
                
                if algorithm == "Naive Backtracking":
                    result = solver.solve_backtracking(board_copy)
                elif algorithm == "Constraint Propagation":
                    result = solver.solve_constraint_propagation(board_copy)
                else:
                    result = solver.solve_mrv(board_copy)
                
                elapsed = time.time() - start_time
                
                if result:
                    st.session_state.current_board = board_copy
                    st.success("✅ Solved!")
                    
                    st.metric("Steps", solver.steps)
                    st.metric("Backtracks", solver.backtracks)
                    st.metric("Time", f"{elapsed*1000:.1f}ms")
                    st.rerun()
                else:
                    st.error("❌ No solution!")
        
        # Visualization solve button
        if st.button("🎬 Solve with Visualization", use_container_width=True):
            st.session_state.solving = True
            
            # Callback for visualization
            def viz_callback(board, cell, state):
                st.session_state.current_board = [row[:] for row in board]
                st.session_state.viz_cell = cell
                st.session_state.viz_state = state
                with grid_placeholder.container():
                    render_sudoku_grid(board, st.session_state.original_board, cell, state)
            
            with st.spinner("Solving with visualization..."):
                solver = SudokuSolver(visualize=True, callback=viz_callback)
                board_copy = [row[:] for row in st.session_state.current_board]
                
                start_time = time.time()
                
                if algorithm == "Naive Backtracking":
                    result = solver.solve_backtracking(board_copy)
                elif algorithm == "Constraint Propagation":
                    result = solver.solve_constraint_propagation(board_copy)
                else:
                    result = solver.solve_mrv(board_copy)
                
                elapsed = time.time() - start_time
                
                if result:
                    st.session_state.current_board = board_copy
                    st.session_state.viz_cell = None
                    st.session_state.viz_state = "normal"
                    st.success("✅ Solved!")
                    
                    st.metric("Steps", solver.steps)
                    st.metric("Backtracks", solver.backtracks)
                    st.metric("Time", f"{elapsed:.2f}s")
                    st.rerun()
                else:
                    st.error("❌ No solution!")
        
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.current_board = [row[:] for row in st.session_state.original_board]
            st.session_state.viz_cell = None
            st.session_state.viz_state = "normal"
            st.rerun()
        
        if st.button("🗑️ Clear All", use_container_width=True):
            st.session_state.current_board = [[0]*9 for _ in range(9)]
            st.session_state.original_board = [[0]*9 for _ in range(9)]
            st.session_state.viz_cell = None
            st.session_state.viz_state = "normal"
            st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Color Legend
        st.markdown("<div style='background:white;padding:20px;border-radius:15px;margin-top:20px;'>", 
                   unsafe_allow_html=True)
        st.subheader("🎨 Color Legend")
        
        st.markdown("""
        <div style='display:flex;align-items:center;margin:5px 0;'>
            <div style='width:30px;height:30px;background:#e3f2fd;border:1px solid #999;margin-right:10px;'></div>
            <span>Original numbers (given)</span>
        </div>
        <div style='display:flex;align-items:center;margin:5px 0;'>
            <div style='width:30px;height:30px;background:#c8e6c9;border:1px solid #999;margin-right:10px;'></div>
            <span>Solved numbers</span>
        </div>
        <div style='display:flex;align-items:center;margin:5px 0;'>
            <div style='width:30px;height:30px;background:#fff9c4;border:1px solid #999;margin-right:10px;'></div>
            <span>Trying value (visualization)</span>
        </div>
        <div style='display:flex;align-items:center;margin:5px 0;'>
            <div style='width:30px;height:30px;background:#ffe0b2;border:1px solid #999;margin-right:10px;'></div>
            <span>Backtracking (visualization)</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Explanation
        st.markdown("<div style='background:white;padding:20px;border-radius:15px;margin-top:20px;'>", 
                   unsafe_allow_html=True)
        st.subheader("📚 CSP Concepts")
        
        with st.expander("What is CSP?"):
            st.write("""
            **Constraint Satisfaction Problem:**
            - **Variables**: 81 cells
            - **Domain**: Numbers 1-9
            - **Constraints**: Row, Column, 3×3 Box rules
            """)
        
        with st.expander("MRV (Minimum Remaining Values)"):
            st.write("""
            - Choose cell with **fewest possible values** first
            - **"Fail first"** principle
            - Detects problems early
            """)
        
        with st.expander("Forward Checking"):
            st.write("""
            - After placing a number, **remove it from related cells**
            - If any cell has **0 options** → backtrack immediately
            - Prevents futile search
            """)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align:center;color:white;opacity:0.8;'>
            <p>Created for AI Course Evaluation | Module 3: CSP</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
