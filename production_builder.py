# production_builder.py

def extract_productions_from_reductions(action_table, item_sets):
    """
    Extract productions by finding which items cause each reduction in the ACTION table.
    
    For each reduction rN in the ACTION table, we find the state that performs that
    reduction and extract the corresponding complete production from that state's items.
    """
    productions = {}
    
    # Build a map: reduction_number -> states that use it
    reduction_states = {}
    for state, actions in action_table.items():
        for terminal, action in actions.items():
            if action.startswith('r') and action not in ['r', 'acc']:
                try:
                    reduction_num = int(action[1:])
                    if reduction_num not in reduction_states:
                        reduction_states[reduction_num] = []
                    reduction_states[reduction_num].append(state)
                except ValueError:
                    pass
    
    if not reduction_states:
        print("WARNING: No reductions found in ACTION table")
        return {}
    
    # For each reduction number, find the production
    for reduction_num in sorted(reduction_states.keys()):
        states = reduction_states[reduction_num]
        
        # Find a complete item (dot at end) in one of these states
        found = False
        for state in states:
            if state not in item_sets:
                continue
            
            for (lhs, rhs, dot_pos) in item_sets[state]:
                # A complete item has the dot at the end
                if dot_pos == len(rhs):
                    # Store this production if not already found
                    if reduction_num not in productions:
                        productions[reduction_num] = (lhs, rhs[:])  # Make a copy of rhs
                        found = True
                        break
            
            if found:
                break
        
        if not found:
            print(f"WARNING: Could not find production for r{reduction_num}")
    
    # Display extracted productions
    print("\n=== EXTRACTED PRODUCTIONS ===")
    for num in sorted(productions.keys()):
        lhs, rhs = productions[num]
        rhs_str = ' '.join(rhs) if rhs else 'ε'
        print(f"r{num}: {lhs} -> {rhs_str}")
    print()
    
    return productions


def extract_productions(item_sets):
    """
    Simple extraction of all complete productions from item sets.
    Used as fallback if ACTION table method fails.
    """
    productions = {}
    seen = set()
    count = 1

    for state_num in sorted(item_sets.keys(), key=int):
        state_items = item_sets[state_num]
        
        for (left, right, dot) in state_items:
            if dot == len(right):
                rhs_tuple = tuple(right)
                if (left, rhs_tuple) not in seen:
                    seen.add((left, rhs_tuple))
                    productions[count] = (left, list(rhs_tuple))
                    count += 1

    return productions