# production_builder.py

# This function extracts productions by scanning reduction actions in the ACTION table.
# It looks for each reduction rN, finds the state that performs it, and then searches in
# the LR(1) item sets for a completed item (dot at end). That item represents the production.
def extract_productions_from_reductions(LALR_action, item_sets):

    productions = {}
    
    # Build a map reduction_number -> list of states that perform this reduction
    reduction_states = {}
    for state, actions in LALR_action.items():
        for terminal, action in actions.items():

            # Check if the action is a reduction rN 
            if action.startswith('r'):
                
                reduction_num = int(action[1:])
                    
                # Collect all states using this reduction number
                if reduction_num not in reduction_states:
                    reduction_states[reduction_num] = []
                reduction_states[reduction_num].append(state)

    
    # For each reduction number, extract the matching production from item_sets
    for reduction_num in sorted(reduction_states.keys()):
        states = reduction_states[reduction_num]
        
        found = False
        # Look for a complete item (dot at the end) inside one of the states
        for state in states:
            original_states = state.split(',')
    
            for original_state in original_states:
                if original_state not in item_sets:
                  continue
            
                for (left_side, right_side, dot_pos) in item_sets[original_state]:

                    # Completed item means dot at the end of RHS
                    if dot_pos == len(right_side):

                        # Store the production only once for each reduction number
                         if reduction_num not in productions:
                            productions[reduction_num] = (left_side, right_side)
                            found = True
                            break
            
                if found:
                 break

    # Print all extracted productions for debugging and verification
    print("\n=== EXTRACTED PRODUCTIONS ===")
    for num in sorted(productions.keys()):
        left_side, right_side = productions[num]
        right_side_str = ' '.join(right_side) if right_side else 'ε'
        print(f"r{num}: {left_side} -> {right_side_str}")
    print()
    
    return productions