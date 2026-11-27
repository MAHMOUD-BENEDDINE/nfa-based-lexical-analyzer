from collections import Counter


EPS = "ε"

START = "q0"

KEYWORDS = {"if", "else", "while", "int", "float"}
SEPARATORS = {";", ",", "(", ")", "{", "}"}

# ---------------- transition function δ ----------------
DELTA = {
    # q0 : ε-transitions to every sub-automaton
    ("q0", EPS): {"q1", "q3", "q7", "q9", "q12", "q15", "q18", "q20"},

    # identifier
    ("q1", "letter"): {"q2"},
    ("q2", "letter"): {"q2"},
    ("q2", "digit"):  {"q2"},

    # integer / real
    ("q3", "digit"): {"q4"},
    ("q4", "digit"): {"q4"},
    ("q4", "."):     {"q5"},
    ("q5", "digit"): {"q6"},
    ("q6", "digit"): {"q6"},

    # + - *
    ("q7", "+"): {"q8"},
    ("q7", "-"): {"q8"},
    ("q7", "*"): {"q8"},

    # =  and  ==
    ("q9", "="):  {"q10"},
    ("q10", "="): {"q11"},

    # <  >  !   and   <=  >=  !=
    ("q12", "<"): {"q13"},
    ("q12", ">"): {"q13"},
    ("q12", "!"): {"q13"},
    ("q13", "="): {"q14"},

    # /   and   // comment
    ("q15", "/"):     {"q16"},
    ("q16", "/"):     {"q17"},
    ("q17", "not_nl"): {"q17"},

    # separators
    ("q18", "sep"): {"q19"},

    # whitespace
    ("q20", "space"): {"q21"},
    ("q21", "space"): {"q21"},
}

# ---------------- final states F (with the token they recognise) ----------------
FINAL = {
    "q2":  "IDENTIFIER",   # (checked against KEYWORDS afterwards)
    "q4":  "INTEGER",
    "q6":  "REAL",
    "q8":  "OPERATOR",
    "q10": "ASSIGNMENT",
    "q11": "OPERATOR",     # ==
    "q13": "OPERATOR",     # <  >  !
    "q14": "OPERATOR",     # <= >= !=
    "q16": "OPERATOR",     # /
    "q17": "COMMENT",
    "q19": "SEPARATOR",
    "q21": "WHITESPACE",
}

SKIPPED = {"COMMENT", "WHITESPACE"}


# ---------------------------------------------------------------
#  Which symbols of Σ does a real character belong to?
# ---------------------------------------------------------------
def symbols_of(c):
    syms = {c}                      # the character itself (+ - * / < > ! = .)
    if c.isalpha() or c == "_":
        syms.add("letter")
    if c.isdigit():
        syms.add("digit")
    if c.isspace():
        syms.add("space")
    if c in SEPARATORS:
        syms.add("sep")
    if c != "\n":
        syms.add("not_nl")
    return syms


# ---------------------------------------------------------------
#  NFA simulation
# ---------------------------------------------------------------
def epsilon_closure(states):
    """All states reachable from `states` using only ε-transitions."""
    closure = set(states)
    stack = list(states)
    while stack:
        q = stack.pop()
        for nxt in DELTA.get((q, EPS), set()):
            if nxt not in closure:
                closure.add(nxt)
                stack.append(nxt)
    return closure


def move(states, c):
    """δ(states, c) followed by ε-closure."""
    result = set()
    for q in states:
        for sym in symbols_of(c):
            result |= DELTA.get((q, sym), set())
    return epsilon_closure(result)


def longest_match(text, pos):
    """Run the NFA from text[pos]. Keep going while the set of current
    states is not empty; remember the last time a final state was active.
    Returns (end_position, token_type) or None."""
    current = epsilon_closure({START})
    best = None
    j = pos

    while True:
        finals = [FINAL[q] for q in current if q in FINAL]
        if finals:
            best = (j, finals[0])

        if j >= len(text):
            break

        current = move(current, text[j])
        if not current:             # dead configuration
            break
        j += 1

    return best


# ---------------------------------------------------------------
#  Lexical analysis
# ---------------------------------------------------------------
def lexical_analysis(source_code):
    tokens, errors = [], []
    i, line, column = 0, 1, 1

    def advance_position(text):
        nonlocal line, column
        for c in text:
            if c == "\n":
                line += 1
                column = 1
            else:
                column += 1

    while i < len(source_code):
        match = longest_match(source_code, i)

        if match is None:
            errors.append(
                f"Lexical error: {source_code[i]!r} "
                f"at line {line}, column {column}"
            )
            advance_position(source_code[i])
            i += 1
            continue

        end, token_type = match
        lexeme = source_code[i:end]

        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        if token_type not in SKIPPED:
            tokens.append((token_type, lexeme, line))

        advance_position(lexeme)
        i = end

    statistics = Counter(t[0] for t in tokens)
    return tokens, errors, statistics


# ---------------------------------------------------------------
#  TEST PROGRAM
# ---------------------------------------------------------------
if __name__ == "__main__":
    source = """int x = 10; // initialize x
float y = 2.5;
int it = hghghg
if (x >= 10) {
    x = x + 1;
}
"""

    tokens, errors, statistics = lexical_analysis(source)

    print("TOKENS:")
    for token in tokens:
        print(token)

    print("\nLEXICAL ERRORS:")
    if errors:
        for error in errors:
            print(error)
    else:
        print("No lexical errors.")

    print("\nTOKEN STATISTICS:")
    print("Total tokens:", len(tokens))
    for token_type, count in sorted(statistics.items()):
        print(f"{token_type}: {count}")