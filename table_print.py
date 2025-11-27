# Printing using tabulate for clear output
from tabulate import tabulate

def print_LALR_table(LALR_action, LALR_goto):

    all_terminals = sorted({t for row in LALR_action.values() for t in row})
    all_nonterminals = sorted({n for row in LALR_goto.values() for n in row})

    headers = ["State"] + all_terminals + all_nonterminals
    rows = []

    def state_sort_key(name):
        return [int(x) for x in name.split(",")]

    for state in sorted(LALR_action.keys(), key=state_sort_key):
        row = [state]

        for t in all_terminals:
            row.append(LALR_action[state].get(t, ""))

        for n in all_nonterminals:
            row.append(LALR_goto[state].get(n, ""))

        rows.append(row)

    print("\n================ LALR(1) TABLE ================\n")
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))