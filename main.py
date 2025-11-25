from input_reader import read_LR1_item_sets, read_LR1_tables
from state_merger import merge_LR_states
from LALR_converter import create_LALR_tables
from table_print import print_LALR_table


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
