# This function merges LR1 states that have the same LR0 core.
# States that share same core are combined into one LALR1 state.
# The merged state uses the lowest numbered state as its name .
def merge_LR_states(item_sets):

    # 1. Group LR0 cores and collect all states that share same core
    core_groups = {}   

    for state, items in item_sets.items():

        # 2. Build a core: left, right, dot tuples sorted for this state
        core = tuple(sorted((left, tuple(right), dot) for (left, right, dot) in items))

        if core not in core_groups:
            core_groups[core] = []

        core_groups[core].append(state)

    merged_states = {}

    # 3. For each core group, choose the smallest state number as the merged name
    for core, states in core_groups.items():

        ordered = sorted(states, key=int)
        # Name the merged state in this forumla state,state
        merged_name = ",".join(ordered)

        # 4. Map every old state in this group to the merged state name
        for s in ordered:
            merged_states[s] = merged_name

    # 5. Return the mapping from old LR1 states to merged LALR1 states
    return merged_states


