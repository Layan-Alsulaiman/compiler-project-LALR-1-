# This function merges LR1 states that have the same LR0 core.
# States that share the same core are combined into one LALR1 state.
# The merged state uses the LOWEST numbered state as its name (e.g., states 5 and 12 become state 5).
def merge_LR_states(item_sets):

    # groups LR0 cores and stores all states that share the same core
    core_groups = {}   

    for state, items in item_sets.items():

        core = tuple(sorted((left, tuple(right), dot) for (left, right, dot) in items))

        if core not in core_groups:
            core_groups[core] = []

        core_groups[core].append(state)

    merged_states = {}

    for core, states in core_groups.items():

        ordered = sorted(states, key=int)
        # Use the LOWEST state number as the merged name
        merged_name = ordered[0]

        for s in ordered:
            merged_states[s] = merged_name

    return merged_states