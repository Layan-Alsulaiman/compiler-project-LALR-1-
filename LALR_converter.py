
# This function creates the LALR1 ACTION and GOTO tables.
# It takes the LR1 ACTION table, the LR1 GOTO table and the merged states.
# Every LR1 state is mapped to its merged LALR1 state name.
# Shift targets are also converted to their merged names.
# If an ACTION or GOTO entry creates a conflict after merging the conflict is added to the coflict list.
def create_LALR_tables(action_LR1, goto_LR1, merged_states):

    LALR_action = {}
    LALR_goto = {}
    conflicts = []

    # 1. Get all merged state names ("4,11", "5,12", ...)
    merged_names = sorted(set(merged_states.values()), key=lambda x: [int(v) for v in x.split(",")])

    # 2. Create empty rows for each merged state
    for m in merged_names:
        LALR_action[m] = {}
        LALR_goto[m] = {}

    # 3. Reverse index: merged_name → list of old states
    reverse_map = {}
    for old, new in merged_states.items():
        reverse_map.setdefault(new, []).append(old)

    # 4. Build ACTION rows by merging all grouped states
    for merged_name, old_states in reverse_map.items():

        for old in old_states:
            if old not in action_LR1:
                continue

            for symbol, action in action_LR1[old].items():

                # Convert shift target from old names → merged names
                if action.startswith("s"):
                    target_old = action[1:]
                    target_new = merged_states[target_old]
                    action_new = "s" + target_new
                else:
                    action_new = action  # reduce or acc

                # Conflict check
                if symbol in LALR_action[merged_name] and LALR_action[merged_name][symbol] != action_new:
                    conflicts.append(
                        f"Conflict in ACTION[{merged_name}, {symbol}]: "
                        f"{LALR_action[merged_name][symbol]} vs {action_new}"
                    )
                else:
                    LALR_action[merged_name][symbol] = action_new

    # 5. Build GOTO rows similarly
    for merged_name, old_states in reverse_map.items():

        for old in old_states:
            if old not in goto_LR1:
                continue

            for nonterminal, target_old in goto_LR1[old].items():

                target_new = merged_states[target_old]

                # Conflict check
                if nonterminal in LALR_goto[merged_name] and LALR_goto[merged_name][nonterminal] != target_new:
                    conflicts.append(
                        f"Conflict in GOTO[{merged_name}, {nonterminal}]: "
                        f"{LALR_goto[merged_name][nonterminal]} vs {target_new}"
                    )
                else:
                    LALR_goto[merged_name][nonterminal] = target_new

    return LALR_action, LALR_goto, conflicts

