# production_builder.py

# This function extracts productions by scanning reduction actions in the ACTION table.
# It looks for each reduction rN, finds the state that performs it, and then searches in
# the LR(1) item sets for a completed item (dot at end). That item represents the production.
def extract_productions_from_reductions(action_table, item_sets):

    productions = {}
    
    # 1. Build a map reduction_number -> list of states that perform this reduction
    reduction_states = {}
    for state, actions in action_table.items():
        for terminal, action in actions.items():

            # 2. Check if the action is a reduction rN (ignore 'acc' or invalid values)
            if action.startswith('r') and action not in ['r', 'acc']:
                try:
                    reduction_num = int(action[1:])
                    
                    # 3. Collect all states using this reduction number
                    if reduction_num not in reduction_states:
                        reduction_states[reduction_num] = []
                    reduction_states[reduction_num].append(state)

                except ValueError:
                    pass
    
    # 4. For each reduction number, extract the matching production from item_sets
    for reduction_num in sorted(reduction_states.keys()):
        states = reduction_states[reduction_num]
        
        found = False
        # 5. Look for a complete item (dot at the end) inside one of the states
        for state in states:
            original_states = state.split(',')
    
            for original_state in original_states:
                if original_state not in item_sets:
                  continue
            
                for (left_side, right_side, dot_pos) in item_sets[original_state]:

                    # 6. Completed item means dot at the end of RHS
                    if dot_pos == len(right_side):

                        # 7. Store the production only once for each reduction number
                         if reduction_num not in productions:
                            productions[reduction_num] = (left_side, right_side[:])
                            found = True
                            break
            
                if found:
                 break

    # 8. Print all extracted productions for debugging and verification
    print("\n=== EXTRACTED PRODUCTIONS ===")
    for num in sorted(productions.keys()):
        left_side, right_side = productions[num]
        right_side_str = ' '.join(right_side) if right_side else 'ε'
        print(f"r{num}: {left_side} -> {right_side_str}")
    print()
    
    return productions



# This function simply extracts every complete production from all item sets.
# It does not depend on the ACTION table. Used when reduction-based extraction fails.
def extract_productions(item_sets):

    productions = {}
    seen = set()
    count = 1

    # 1. Traverse all states in numerical order
    for state_num in sorted(item_sets.keys(), key=int):
        state_items = item_sets[state_num]
        
        # 2. Look for completed items (dot at end)
        for (left, right, dot) in state_items:
            if dot == len(right):

                # 3. Use a tuple to avoid duplicates
                right_side_tuple = tuple(right)

                # 4. If this production was not seen before, store it
                if (left, right_side_tuple) not in seen:
                    seen.add((left, right_side_tuple))
                    productions[count] = (left, list(right_side_tuple))
                    count += 1

    return productions
