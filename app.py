import numpy as np
import streamlit as st

# ============================================================
# TIC TAC TOE — NumPy + Streamlit
# The board is a NumPy 3x3 integer array:
#   0 = empty, 1 = X, -1 = O
# ============================================================

st.set_page_config(
    page_title="Tic Tac Toe | NumPy Arena",
    page_icon="✕",
    layout="centered",
    initial_sidebar_state="collapsed",
)

EMPTY, X, O = 0, 1, -1
SYMBOLS = {EMPTY: "", X: "X", O: "O"}


def reset_game():
    """Start a fresh round using a NumPy board."""
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = X
    st.session_state.result = None
    st.session_state.winning_cells = []
    st.session_state.moves = 0


def check_winner(board):
    """Check rows, columns, diagonals and draw using NumPy operations."""
    row_sums = np.sum(board, axis=1)
    col_sums = np.sum(board, axis=0)

    if 3 in row_sums or 3 in col_sums:
        return "X"
    if -3 in row_sums or -3 in col_sums:
        return "O"

    main_diag = np.trace(board)
    anti_diag = np.trace(np.fliplr(board))

    if main_diag == 3 or anti_diag == 3:
        return "X"
    if main_diag == -3 or anti_diag == -3:
        return "O"

    if not np.any(board == EMPTY):
        return "DRAW"

    return None


def find_winning_cells(board, winner):
    """Return the three winning coordinates for visual highlighting."""
    target = X if winner == "X" else O
    lines = [
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]
    for line in lines:
        if all(board[r, c] == target for r, c in line):
            return line
    return []


def make_move(row, col):
    """Place the current player's mark if the selected cell is empty."""
    board = st.session_state.board

    if st.session_state.result is not None or board[row, col] != EMPTY:
        return

    board[row, col] = st.session_state.current
    st.session_state.moves += 1

    result = check_winner(board)
    if result is not None:
        st.session_state.result = result
        if result in ("X", "O"):
            st.session_state.winning_cells = find_winning_cells(board, result)
    else:
        st.session_state.current *= -1


# Initialize session state
if "board" not in st.session_state:
    reset_game()

# Styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #0b1020;
        --panel: #121a2d;
        --panel2: #18243b;
        --line: #293852;
        --muted: #8ea0ba;
        --text: #f2f6ff;
        --cyan: #55d6e8;
        --coral: #ff8c78;
        --gold: #f5c76a;
    }
    html, body, [class*="css"] {
        font-family: 'Manrope', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(ellipse at 50% -15%, rgba(54, 104, 153, .25), transparent 55%),
          var(--bg);
        color: var(--text);
    }
    .block-container {
        max-width: 780px;
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
    }
    [data-testid="stHeader"] { background: transparent; }
    .eyebrow {
        color: var(--cyan);
        text-transform: uppercase;
        letter-spacing: .22em;
        font: 500 .72rem 'DM Mono', monospace;
        text-align: center;
        margin-bottom: .7rem;
    }
    .hero-title {
        color: var(--text);
        text-align: center;
        font-size: clamp(2.5rem, 7vw, 4.25rem);
        font-weight: 800;
        letter-spacing: -.065em;
        line-height: 1.05;
        margin: 0;
    }
    .hero-title span { color: var(--cyan); }
    .hero-subtitle {
        color: var(--muted);
        text-align: center;
        font-size: .95rem;
        margin-top: .7rem;
        margin-bottom: 2rem;
    }
    .status-panel {
        background: linear-gradient(135deg, #182943, #131d31);
        border: 1px solid #2a405d;
        border-radius: 18px;
        padding: 1.05rem 1.2rem;
        text-align: center;
        margin: .3rem 0 1.2rem 0;
        box-shadow: 0 12px 32px rgba(0,0,0,.18);
    }
    .status-label {
        color: var(--muted);
        font: 500 .68rem 'DM Mono', monospace;
        text-transform: uppercase;
        letter-spacing: .16em;
        margin-bottom: .3rem;
    }
    .status-value {
        color: var(--text);
        font-size: 1.18rem;
        font-weight: 800;
    }
    .status-value.x { color: var(--cyan); }
    .status-value.o { color: var(--coral); }
    .player-card {
        background: #111a2b;
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: .85rem 1rem;
        text-align: center;
        margin-bottom: .9rem;
        min-height: 82px;
    }
    .player-card.active {
        border-color: var(--cyan);
        box-shadow: 0 0 0 1px rgba(85,214,232,.18), 0 8px 24px rgba(0,0,0,.16);
        background: #14263a;
    }
    .player-card.active.o-active {
        border-color: var(--coral);
        box-shadow: 0 0 0 1px rgba(255,140,120,.16), 0 8px 24px rgba(0,0,0,.16);
        background: #2a2029;
    }
    .player-mark {
        font: 500 1.55rem 'DM Mono', monospace;
        line-height: 1.2;
    }
    .player-mark.x { color: var(--cyan); }
    .player-mark.o { color: var(--coral); }
    .player-name {
        color: var(--muted);
        font-size: .73rem;
        margin-top: .25rem;
        letter-spacing: .04em;
    }
    div[data-testid="stButton"] > button {
        width: 100%;
        min-height: 112px;
        border-radius: 16px;
        border: 1px solid #2b3d58;
        background: linear-gradient(145deg, #17243a, #121d30);
        color: #f2f6ff;
        font: 500 2.9rem 'DM Mono', monospace;
        box-shadow: 0 5px 0 #0a1120, 0 9px 18px rgba(0,0,0,.18);
        transition: transform .12s ease, border-color .12s ease, background .12s ease;
        padding: 0;
    }
    div[data-testid="stButton"] > button:hover:not(:disabled) {
        border-color: var(--cyan);
        background: #20334e;
        color: #fff;
        transform: translateY(-2px);
    }
    div[data-testid="stButton"] > button:disabled {
        opacity: 1;
        cursor: default;
        background: #17243a;
        border-color: #2b3d58;
        color: #f2f6ff;
    }
    div[data-testid="stButton"] > button:disabled p {
        opacity: 1;
    }
    .metric-box {
        background: #111a2b;
        border: 1px solid var(--line);
        border-radius: 13px;
        padding: .7rem .4rem;
        text-align: center;
    }
    .metric-number {
        color: var(--text);
        font: 500 1.25rem 'DM Mono', monospace;
    }
    .metric-label {
        color: var(--muted);
        font: 400 .64rem 'DM Mono', monospace;
        letter-spacing: .12em;
        text-transform: uppercase;
        margin-top: .15rem;
    }
    .section-kicker {
        color: var(--muted);
        font: 500 .68rem 'DM Mono', monospace;
        text-transform: uppercase;
        letter-spacing: .16em;
        margin: 1.1rem 0 .65rem 0;
    }
    .numpy-note {
        color: #8192aa;
        text-align: center;
        font-size: .75rem;
        margin-top: 1.35rem;
        line-height: 1.7;
    }
    .numpy-note code {
        color: var(--cyan);
        background: #15243a;
        border: 1px solid #263b58;
        border-radius: 5px;
        padding: .12rem .35rem;
    }
    .stButton button[kind="primary"] {
        background: var(--cyan);
        color: #08121e;
        border: 0;
        font-weight: 800;
        min-height: 2.8rem;
        box-shadow: none;
    }
    .stButton button[kind="secondary"] {
        background: #17243a;
        color: var(--text);
        border: 1px solid #344965;
        min-height: 2.8rem;
        box-shadow: none;
        font-size: .9rem;
    }
    @media (max-width: 600px) {
        .block-container { padding-left: 1rem; padding-right: 1rem; }
        div[data-testid="stButton"] > button { min-height: 88px; font-size: 2.3rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.markdown('<div class="eyebrow">A classic strategy game · Built with NumPy</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">TIC <span>TAC</span> TOE</h1>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Two players. One board. Three in a row wins.</div>', unsafe_allow_html=True)

# Status message
result = st.session_state.result
if result == "DRAW":
    status_text, status_class = "No winner this round — it’s a draw.", ""
elif result in ("X", "O"):
    status_text, status_class = f"Player {result} takes the round!", "x" if result == "X" else "o"
else:
    player = "X" if st.session_state.current == X else "O"
    status_text = f"Player {player} — make your move"
    status_class = "x" if player == "X" else "o"

st.markdown(
    f'<div class="status-panel"><div class="status-label">Game status</div>'
    f'<div class="status-value {status_class}">{status_text}</div></div>',
    unsafe_allow_html=True,
)

# Player indicators
p1_active = st.session_state.result is None and st.session_state.current == X
p2_active = st.session_state.result is None and st.session_state.current == O
p1_col, p2_col = st.columns(2, gap="medium")
with p1_col:
    cls = "player-card active" if p1_active else "player-card"
    st.markdown(
        f'<div class="{cls}"><div class="player-mark x">✕</div>'
        f'<div class="player-name">PLAYER ONE · X {"  /  YOUR TURN" if p1_active else ""}</div></div>',
        unsafe_allow_html=True,
    )
with p2_col:
    cls = "player-card active o-active" if p2_active else "player-card"
    st.markdown(
        f'<div class="{cls}"><div class="player-mark o">○</div>'
        f'<div class="player-name">PLAYER TWO · O {"  /  YOUR TURN" if p2_active else ""}</div></div>',
        unsafe_allow_html=True,
    )

# Board
st.markdown('<div class="section-kicker">Game board</div>', unsafe_allow_html=True)
for row in range(3):
    columns = st.columns(3, gap="small")
    for col in range(3):
        value = int(st.session_state.board[row, col])
        symbol = SYMBOLS[value]
        is_winning = (row, col) in st.session_state.winning_cells
        label = ("✓ " if is_winning else "") + (symbol if symbol else "·")
        columns[col].button(
            label,
            key=f"cell_{row}_{col}",
            on_click=make_move,
            args=(row, col),
            disabled=(value != EMPTY or st.session_state.result is not None),
            use_container_width=True,
            help=f"Row {row + 1}, column {col + 1}" if value == EMPTY else f"Player {symbol} selected this cell",
        )

# Round stats
st.markdown('<div class="section-kicker">Round details</div>', unsafe_allow_html=True)
m1, m2, m3 = st.columns(3)
for col, number, label in [
    (m1, str(st.session_state.moves), "Moves played"),
    (m2, str(9 - st.session_state.moves), "Cells remaining"),
    (m3, "3 × 3", "Board size"),
]:
    with col:
        st.markdown(
            f'<div class="metric-box"><div class="metric-number">{number}</div>'
            f'<div class="metric-label">{label}</div></div>',
            unsafe_allow_html=True,
        )

# Controls
st.write("")
left, right = st.columns([1.2, 1], gap="medium")
with left:
    st.button("↻  Play again", on_click=reset_game, type="primary", use_container_width=True)
with right:
    with st.popover("How to play", use_container_width=True):
        st.markdown(
            """
            **Rules**
            1. Player X starts.
            2. Players take turns selecting an empty square.
            3. First player to make a complete row, column, or diagonal wins.
            4. If all nine squares fill with no winner, the game is a draw.

            **Implementation**
            The board is a NumPy `3 × 3` integer array. Row and column totals,
            `np.trace()` and `np.fliplr()` are used to detect winning lines.
            """
        )

st.markdown(
    '<div class="numpy-note">POWERED BY <code>NumPy</code> ARRAY LOGIC'
    ' &nbsp;·&nbsp; INTERACTIVE UI BY <code>Streamlit</code></div>',
    unsafe_allow_html=True,
)
