from input_reader import read_LR1_item_sets, read_LR1_tables
from state_merger import merge_LR_states
from LALR_converter import create_LALR_tables
from table_print import print_LALR_table
from LALR_generic_parser import run_LALR_parser_generic
from production_builder import extract_productions_from_reductions

print("\n========== LALR(1) CONVERSION PROGRAM ==========\n")

# Read LR1 item sets from the user
item_sets = read_LR1_item_sets()

# Create merge map based on LR0 cores
merge_map = merge_LR_states(item_sets)

# Read LR1 ACTION and GOTO tables from the user
action_LR1, goto_LR1 = read_LR1_tables()

# Create LALR1 ACTION and GOTO tables
LALR_action, LALR_goto, conflicts = create_LALR_tables(action_LR1, goto_LR1, merge_map)

# Print the LALR1 parsing table
print_LALR_table(LALR_action, LALR_goto)

# Check for conflicts
if conflicts:
    print("\nGrammar is not LALR(1)\nConflicts found:\n")
    for conflict in conflicts:
        print(" -", conflict)
else:
    print("\nGrammar is LALR(1)")

# ------------------------------------------------------
# Q2 – LALR(1) PARSER
# ------------------------------------------------------
print("\n========== LALR(1) PARSER ==========\n")

# Extract productions by matching reduction numbers in ACTION table to items
productions = extract_productions_from_reductions(LALR_action, item_sets)

# -------------- READ TERMINALS ------------------------
terminals_input = input("\nEnter terminal symbols (space-separated): ")
terminals = terminals_input.split()
if "$" not in terminals:
    terminals.append("$")

# ---------------- PARSING LOOP -------------------------
while True:
    user_string = input(
        "\nEnter input string to parse (no spaces, or type 'done' to quit): "
    ).strip()

    if user_string.lower() == "done":
        break

    run_LALR_parser_generic(
        LALR_action,
        LALR_goto,
        productions,
        user_string,
        terminals
    )

print("\nProgram finished.\n")