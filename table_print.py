# Printing using tabulate for clear output
from tabulate import tabulate
# This function prints the combined LALR1 ACTION and GOTO tables.
# It collects all terminals from the ACTION table and all nonterminals from the GOTO table.
# It builds one row per state and one column per symbol terminal , nonterminal
# The final table is displayed using tabulate in a clear grid format. 
def print_LALR_table(LALR_action, LALR_goto):

    all_terminals = []
    dollar = None
    for row in LALR_action.values():
     for t in row:
        if t == "$":
           dollar = "$"
           continue
        if t not in all_terminals:
            all_terminals.append(t)
    
    if dollar:
         all_terminals.append(dollar)

    all_nonterminals = []
    for row in LALR_goto.values():
     for n in row:
        if n not in all_nonterminals:
            all_nonterminals.append(n)



    headers = ["State"] + all_terminals + all_nonterminals
    rows = []

    for state in sorted(LALR_action.keys(), key=lambda name: [int(x) for x in name.split(",")]):
        row = [state]

        for t in all_terminals:
            row.append(LALR_action[state].get(t, ""))

        for n in all_nonterminals:
            row.append(LALR_goto[state].get(n, ""))

        rows.append(row)

    print("\n================ LALR(1) TABLE ================\n")

    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
