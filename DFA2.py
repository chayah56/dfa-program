def run_dfa_at_least_three_ones(input_string, show_trace=True):
    # Define DFA components (5-tuple)
    states = {'q0', 'q1', 'q2', 'q3'}
    alphabet = {'0', '1'}
    transition_table = {
        'q0': {'0': 'q0', '1': 'q1'},
        'q1': {'0': 'q1', '1': 'q2'},
        'q2': {'0': 'q2', '1': 'q3'},
        'q3': {'0': 'q3', '1': 'q3'}
    }
    initial_state = 'q0'
    final_states = {'q3'}

    # Validate input symbols against Sigma = {0, 1}
    for symbol in input_string:
        if symbol not in alphabet:
            return False, f"Invalid symbol '{symbol}' (not in Sigma = {{0, 1}})"

    # Initialize current state
    current_state = initial_state

    if show_trace:
        display_str = input_string if input_string != "" else "ε (empty string)"
        print(f"\n--- Execution Trace for Input: '{display_str}' ---")
        print(f"{'Step':<6} | {'Input Symbol':<14} | {'Current State':<15} | {'Next State':<12}")
        print("-" * 55)
        print(f"{0:<6} | {'-':<14} | {'-':<15} | {current_state:<12}")

    # Process input string from left to right
    for step, symbol in enumerate(input_string, start=1):
        prev_state = current_state
        current_state = transition_table[prev_state][symbol]
        if show_trace:
            print(f"{step:<6} | {symbol:<14} | {prev_state:<15} | {current_state:<12}")

    # Check if final state is reached
    is_accepted = current_state in final_states
    result = "Accepted" if is_accepted else "Rejected"

    if show_trace:
        print("-" * 55)
        print(f"Final State: {current_state} -> Result: {result}")

    return is_accepted, result


if __name__ == "__main__":
    print("=== DFA: At Least Three 1s over Sigma = {0, 1} ===")
    user_input = input("Enter a binary string to test: ").strip()
    run_dfa_at_least_three_ones(user_input, show_trace=True)
