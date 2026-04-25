// Global Variables
let board = Array(9).fill(null).map(() => Array(9).fill(0));
let originalBoard = Array(9).fill(null).map(() => Array(9).fill(0));
let solving = false;
let steps = 0;
let backtracks = 0;
let startTime = 0;

// Sample Puzzles
const puzzles = {
    easy: [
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
    medium: [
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
    hard: [
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,3,0,8,5],
        [0,0,1,0,2,0,0,0,0],
        [0,0,0,5,0,7,0,0,0],
        [0,0,4,0,0,0,1,0,0],
        [0,9,0,0,0,0,0,0,0],
        [5,0,0,0,0,0,0,7,3],
        [0,0,2,0,1,0,0,0,0],
        [0,0,0,0,4,0,0,0,9]
    ],
    expert: [
        [0,0,0,0,0,0,0,1,2],
        [0,0,0,0,3,5,0,0,0],
        [0,0,0,6,0,0,0,7,0],
        [7,0,0,0,0,0,3,0,0],
        [0,0,0,4,0,0,8,0,0],
        [1,0,0,0,0,0,0,0,0],
        [0,0,0,1,2,0,0,0,0],
        [0,8,0,0,0,0,0,4,0],
        [0,5,0,0,0,0,6,0,0]
    ]
};

// Initialize the board
function initBoard() {
    const grid = document.getElementById('sudokuGrid');
    grid.innerHTML = '';
    
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            const cell = document.createElement('div');
            cell.className = 'sudoku-cell';
            cell.dataset.row = i;
            cell.dataset.col = j;
            
            const input = document.createElement('input');
            input.type = 'text';
            input.maxLength = 1;
            input.addEventListener('input', (e) => handleInput(e, i, j));
            
            cell.appendChild(input);
            grid.appendChild(cell);
        }
    }
    
    updateAlgorithmInfo();
}

// Handle user input
function handleInput(e, row, col) {
    const value = e.target.value;
    if (value === '' || (value >= '1' && value <= '9')) {
        board[row][col] = value === '' ? 0 : parseInt(value);
        originalBoard[row][col] = board[row][col];
        updateCell(row, col, board[row][col], board[row][col] !== 0 ? 'original' : '');
    } else {
        e.target.value = '';
    }
}

// Update cell display
function updateCell(row, col, value, className = '') {
    const grid = document.getElementById('sudokuGrid');
    const index = row * 9 + col;
    const cell = grid.children[index];
    const input = cell.querySelector('input');
    
    input.value = value === 0 ? '' : value;
    cell.className = 'sudoku-cell ' + className;
    
    if (className === 'original') {
        input.disabled = true;
    }
}

// Load a puzzle
function loadPuzzle(difficulty) {
    if (solving) {
        alert('Please wait for the current solving process to finish!');
        return;
    }
    
    board = puzzles[difficulty].map(row => [...row]);
    originalBoard = puzzles[difficulty].map(row => [...row]);
    
    const grid = document.getElementById('sudokuGrid');
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            updateCell(i, j, board[i][j], board[i][j] !== 0 ? 'original' : '');
        }
    }
    
    resetStats();
}

// Clear the board
function clearBoard() {
    if (solving) {
        alert('Please wait for the current solving process to finish!');
        return;
    }
    
    board = Array(9).fill(null).map(() => Array(9).fill(0));
    originalBoard = Array(9).fill(null).map(() => Array(9).fill(0));
    
    const grid = document.getElementById('sudokuGrid');
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            const cell = grid.children[i * 9 + j];
            const input = cell.querySelector('input');
            input.value = '';
            input.disabled = false;
            cell.className = 'sudoku-cell';
        }
    }
    
    resetStats();
}

// Reset to original
function resetBoard() {
    if (solving) {
        alert('Please wait for the current solving process to finish!');
        return;
    }
    
    board = originalBoard.map(row => [...row]);
    
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            updateCell(i, j, board[i][j], board[i][j] !== 0 ? 'original' : '');
        }
    }
    
    resetStats();
}

// Reset statistics
function resetStats() {
    steps = 0;
    backtracks = 0;
    document.getElementById('stepsCount').textContent = '0';
    document.getElementById('backtrackCount').textContent = '0';
    document.getElementById('timeElapsed').textContent = '0ms';
}

// Update statistics
function updateStats() {
    document.getElementById('stepsCount').textContent = steps;
    document.getElementById('backtrackCount').textContent = backtracks;
    const elapsed = Date.now() - startTime;
    document.getElementById('timeElapsed').textContent = elapsed + 'ms';
}

// Check if number is valid in position
function isValid(board, row, col, num) {
    // Check row
    for (let x = 0; x < 9; x++) {
        if (board[row][x] === num) return false;
    }
    
    // Check column
    for (let x = 0; x < 9; x++) {
        if (board[x][col] === num) return false;
    }
    
    // Check 3x3 box
    let startRow = row - row % 3;
    let startCol = col - col % 3;
    for (let i = 0; i < 3; i++) {
        for (let j = 0; j < 3; j++) {
            if (board[i + startRow][j + startCol] === num) return false;
        }
    }
    
    return true;
}

// Find empty cell
function findEmpty(board) {
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            if (board[i][j] === 0) return [i, j];
        }
    }
    return null;
}

// Naive Backtracking Algorithm
async function solveBacktracking(board, visualize = true) {
    const empty = findEmpty(board);
    if (!empty) return true;
    
    const [row, col] = empty;
    
    for (let num = 1; num <= 9; num++) {
        steps++;
        
        if (visualize) {
            updateCell(row, col, num, 'trying');
            updateStats();
            await sleep(getDelay());
        }
        
        if (isValid(board, row, col, num)) {
            board[row][col] = num;
            
            if (visualize) {
                updateCell(row, col, num, 'correct');
            }
            
            if (await solveBacktracking(board, visualize)) {
                return true;
            }
            
            // Backtrack
            backtracks++;
            board[row][col] = 0;
            
            if (visualize) {
                updateCell(row, col, 0, 'backtrack');
                updateStats();
                await sleep(getDelay());
            }
        }
    }
    
    return false;
}

// Constraint Propagation
function getPossibleValues(board, row, col) {
    if (board[row][col] !== 0) return [];
    
    const possible = new Set([1, 2, 3, 4, 5, 6, 7, 8, 9]);
    
    // Remove values from same row
    for (let x = 0; x < 9; x++) {
        possible.delete(board[row][x]);
    }
    
    // Remove values from same column
    for (let x = 0; x < 9; x++) {
        possible.delete(board[x][col]);
    }
    
    // Remove values from same 3x3 box
    const startRow = row - row % 3;
    const startCol = col - col % 3;
    for (let i = 0; i < 3; i++) {
        for (let j = 0; j < 3; j++) {
            possible.delete(board[i + startRow][j + startCol]);
        }
    }
    
    return Array.from(possible);
}

// Constraint Propagation Algorithm
async function solveConstraintPropagation(board, visualize = true) {
    const empty = findEmpty(board);
    if (!empty) return true;
    
    const [row, col] = empty;
    const possibleValues = getPossibleValues(board, row, col);
    
    for (let num of possibleValues) {
        steps++;
        
        if (visualize) {
            updateCell(row, col, num, 'trying');
            updateStats();
            await sleep(getDelay());
        }
        
        board[row][col] = num;
        
        if (visualize) {
            updateCell(row, col, num, 'correct');
        }
        
        if (await solveConstraintPropagation(board, visualize)) {
            return true;
        }
        
        // Backtrack
        backtracks++;
        board[row][col] = 0;
        
        if (visualize) {
            updateCell(row, col, 0, 'backtrack');
            updateStats();
            await sleep(getDelay());
        }
    }
    
    return false;
}

// MRV (Minimum Remaining Values) Heuristic
function findMRVCell(board) {
    let minCount = 10;
    let selectedCell = null;
    
    for (let i = 0; i < 9; i++) {
        for (let j = 0; j < 9; j++) {
            if (board[i][j] === 0) {
                const possibleValues = getPossibleValues(board, i, j);
                if (possibleValues.length < minCount) {
                    minCount = possibleValues.length;
                    selectedCell = [i, j];
                }
            }
        }
    }
    
    return selectedCell;
}

// MRV + Forward Checking Algorithm
async function solveMRV(board, visualize = true) {
    const cell = findMRVCell(board);
    if (!cell) return true;
    
    const [row, col] = cell;
    const possibleValues = getPossibleValues(board, row, col);
    
    if (possibleValues.length === 0) return false;
    
    for (let num of possibleValues) {
        steps++;
        
        if (visualize) {
            updateCell(row, col, num, 'trying');
            updateStats();
            await sleep(getDelay());
        }
        
        board[row][col] = num;
        
        if (visualize) {
            updateCell(row, col, num, 'correct');
        }
        
        if (await solveMRV(board, visualize)) {
            return true;
        }
        
        // Backtrack
        backtracks++;
        board[row][col] = 0;
        
        if (visualize) {
            updateCell(row, col, 0, 'backtrack');
            updateStats();
            await sleep(getDelay());
        }
    }
    
    return false;
}

// Main solve function
async function solveSudoku() {
    if (solving) {
        alert('Already solving!');
        return;
    }
    
    const algorithm = document.querySelector('input[name="algorithm"]:checked').value;
    
    solving = true;
    resetStats();
    startTime = Date.now();
    
    // Create a copy of the board
    const boardCopy = board.map(row => [...row]);
    
    let result = false;
    try {
        if (algorithm === 'backtracking') {
            result = await solveBacktracking(boardCopy, true);
        } else if (algorithm === 'constraint') {
            result = await solveConstraintPropagation(boardCopy, true);
        } else if (algorithm === 'mrv') {
            result = await solveMRV(boardCopy, true);
        }
        
        if (result) {
            board = boardCopy;
            alert('✅ Sudoku solved successfully!\n\nSteps: ' + steps + '\nBacktracks: ' + backtracks);
        } else {
            alert('❌ No solution exists for this puzzle!');
        }
    } catch (error) {
        console.error('Error solving:', error);
        alert('Error occurred while solving!');
    }
    
    solving = false;
}

// Solve instantly without visualization
async function solveInstant() {
    if (solving) {
        alert('Already solving!');
        return;
    }
    
    const algorithm = document.querySelector('input[name="algorithm"]:checked').value;
    
    solving = true;
    resetStats();
    startTime = Date.now();
    
    // Create a copy of the board
    const boardCopy = board.map(row => [...row]);
    
    let result = false;
    try {
        if (algorithm === 'backtracking') {
            result = await solveBacktracking(boardCopy, false);
        } else if (algorithm === 'constraint') {
            result = await solveConstraintPropagation(boardCopy, false);
        } else if (algorithm === 'mrv') {
            result = await solveMRV(boardCopy, false);
        }
        
        if (result) {
            board = boardCopy;
            // Update all cells
            for (let i = 0; i < 9; i++) {
                for (let j = 0; j < 9; j++) {
                    if (originalBoard[i][j] === 0) {
                        updateCell(i, j, board[i][j], 'correct');
                    }
                }
            }
            updateStats();
            alert('✅ Sudoku solved successfully!\n\nSteps: ' + steps + '\nBacktracks: ' + backtracks + '\nTime: ' + (Date.now() - startTime) + 'ms');
        } else {
            alert('❌ No solution exists for this puzzle!');
        }
    } catch (error) {
        console.error('Error solving:', error);
        alert('Error occurred while solving!');
    }
    
    solving = false;
}

// Sleep function for visualization
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Get delay based on slider
function getDelay() {
    const speed = document.getElementById('speedSlider').value;
    return Math.max(1, 101 - speed);
}

// Update algorithm info
function updateAlgorithmInfo() {
    const algorithmInfos = {
        backtracking: '<strong>Naive Backtracking:</strong> Tries values 1-9 sequentially, backtracks on conflicts. Simple but slower.',
        constraint: '<strong>Constraint Propagation:</strong> Only tries values that don\'t violate constraints. Reduces search space significantly.',
        mrv: '<strong>MRV + Forward Checking:</strong> Chooses cell with fewest possibilities (MRV heuristic) and only valid values. Most efficient!'
    };
    
    const radios = document.querySelectorAll('input[name="algorithm"]');
    radios.forEach(radio => {
        radio.addEventListener('change', (e) => {
            document.getElementById('algoInfo').innerHTML = algorithmInfos[e.target.value];
        });
    });
}

// Initialize on page load
window.addEventListener('DOMContentLoaded', () => {
    initBoard();
    loadPuzzle('easy');
});
