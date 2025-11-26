# Printing using tabulate for clear output
from tabulate import tabulate

def print_LALR_table(lalr_action, lalr_goto):

    all_terminals = sorted({t for row in lalr_action.values() for t in row})
    all_nonterminals = sorted({n for row in lalr_goto.values() for n in row})

    headers = ["State"] + all_terminals + all_nonterminals
    rows = []

    def state_sort_key(name):
        return [int(x) for x in name.split(",")]

    for state in sorted(lalr_action.keys(), key=state_sort_key):
        row = [state]

        for t in all_terminals:
            row.append(lalr_action[state].get(t, ""))

        for n in all_nonterminals:
            row.append(lalr_goto[state].get(n, ""))

        rows.append(row)

    print("\n================ LALR(1) TABLE ================\n")
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))