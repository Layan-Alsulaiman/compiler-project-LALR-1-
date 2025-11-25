
# This function creates the LALR1 ACTION and GOTO tables.
# It takes the LR1 ACTION table, the LR1 GOTO table and the merged states.
# Every LR1 state is mapped to its merged LALR1 state name.
# Shift targets are also converted to their merged names.
# If an ACTION or GOTO entry creates a conflict after merging the conflict is added to the coflict list.
def create_LALR_tables(action_LR1, goto_LR1, merged_states):

    lalr_action = {}
    lalr_goto = {}
    conflicts = []

    # Create empty rows for every merged state
    for new_state in set(merged_states.values()):
        lalr_action[new_state] = {}
        lalr_goto[new_state] = {}

    # Create ACTION entries
    for old_state, row in action_LR1.items():

        if old_state not in merged_states:
            print(f"State {old_state} missing in merged_states. Stopping program.")
            exit()

        new_state = merged_states[old_state]

        for symbol, action in row.items():

            # Convert shift target
            if action.startswith("s"):
                target_old = action[1:]

                if target_old not in merged_states:
                    print(f"Unknown shift target {target_old}. Stopping program.")
                    exit()

                target_new = merged_states[target_old]
                action_new = "s" + target_new
            else:
                action_new = action  # reduce or accept

            # Check for conflict
            if symbol in lalr_action[new_state] and lalr_action[new_state][symbol] != action_new:
                conflicts.append(
                    f"Conflict in ACTION[{new_state}, {symbol}]: "
                    f"{lalr_action[new_state][symbol]} vs {action_new}"
                )
            else:
                lalr_action[new_state][symbol] = action_new

    # Create GOTO entries
    for old_state, row in goto_LR1.items():

        if old_state not in merged_states:
            print(f"State {old_state} missing in merged_states. Stopping program.")
            exit()

        new_state = merged_states[old_state]

        for nonterminal, target_old in row.items():

            if target_old not in merged_states:
                print(f"Unknown GOTO target {target_old}. Stopping program.")
                exit()

            target_new = merged_states[target_old]

            # Check for conflict
            if nonterminal in lalr_goto[new_state] and lalr_goto[new_state][nonterminal] != target_new:
                conflicts.append(
                    f"Conflict in GOTO[{new_state}, {nonterminal}]: "
                    f"{lalr_goto[new_state][nonterminal]} vs {target_new}"
                )
            else:
                lalr_goto[new_state][nonterminal] = target_new

    return lalr_action, lalr_goto, conflicts
