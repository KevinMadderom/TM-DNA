"""
CSCI 435 - Formal Languages and Automata Theory (Fall 2026)
Project: Turing Machine for DNA Complementary Palindrome Recognition

Team members:
    - Kevin Madderom
    - Benjamin Bina
    - Madalynn Sauter

Part 2: Implementation
Build a working simulator in Python that:
    - Accepts a DNA string as input on the tape
    - Simulates head movement, state transitions and tape rewrites step by step
    - Prints each step: current state, tape contents, head position,
      e.g.) a1a2a3q2a4a5 where the current state = q2,
      tape contents = a1a2a3a4a5, the head position is at a4.
    - Returns ACCEPT or REJECT with a reason i.e. explain the reason of rejection.
"""

class DNAPalindromeTM:
    """
    Deterministic single-tape Turing Machine deciding whether a DNA string over Sigma = {A, T, G, C}
    is a complementary palindrome: w = (w^c)^R
    """

    BLANK = "_"
    MARK = "X"
    INPUT_ALPHABET = {"A", "T", "G", "C"}
    EXPECTED_COMPLEMENT = {"q5": "T", "q6": "A", "q7": "C", "q8": "G"}

    def __init__(self):
        self.start_state = "q0"
        self.accept_state = "q10"
        self.reject_state = "q11"
        self.delta = self._build_transitions()

    def _build_transitions(self):
        """
        Builds the transition function delta:
        (current_state, read_symbol) -> (next_state, write_symbol, move_dir)
        """
        delta = {}
        non_blank = ["A", "T", "G", "C", self.MARK]

        # q0 marks leftmost unmarked base as X and branch to its scan state
        # skips already marked X's to the right and accepts if only blanks remain
        delta[("q0", "A")] = ("q1", self.MARK, "R")
        delta[("q0", "T")] = ("q2", self.MARK, "R")
        delta[("q0", "G")] = ("q3", self.MARK, "R")
        delta[("q0", "C")] = ("q4", self.MARK, "R")
        delta[("q0", self.MARK)] = ("q0", self.MARK, "R")
        delta[("q0", self.BLANK)] = ("q10", self.BLANK, "R")

        # q1-q4 scan right past all non-blank symbols until the trailing blank,
        # then step left to complemnent-checking state (q5-q8)
        scan_to_check = [("q1", "q5"), ("q2", "q6"), ("q3", "q7"), ("q4", "q8")]
        for scan_state, check_state in scan_to_check:
            for sym in non_blank:
                delta[(scan_state, sym)] = (scan_state, sym, "R")
            delta[(scan_state, self.BLANK)] = (check_state, self.BLANK, "L")

        # q5-q8 skip marked X's moving left, if the rightmost unmarked base matches 
        # expected complement, mark it as X and rewind, otherwise reject
        for check_state, expected in self.EXPECTED_COMPLEMENT.items():
            for sym in ["A", "T", "G", "C", self.MARK, self.BLANK]:
                if sym == expected:
                    delta[(check_state, sym)] = ("q9", self.MARK, "L")
                elif sym == self.MARK:
                    delta[(check_state, sym)] = (check_state, self.MARK, "L")
                else:
                    delta[(check_state, sym)] = ("q11", sym, "R")

        for sym in non_blank:
            delta[("q9", sym)] = ("q9", sym, "L")
        delta[("q9", self.BLANK)] = ("q0", self.BLANK, "R")

        return delta

    def _format_config(self, tape, head, state):
        """
        Formats the instantaneous description as a1a2a3q2a4a5, where 
        state sits immediately to the left of the symbol under the head.
        """
        left = "".join(tape[:head])
        right = "".join(tape[head:])
        return f"{left}{state}{right}"

    def run(self, input_string):
        """
        Simulates the Turing Machine on input_string and returns
        input_string, output, reason, and trace_lines
        """
        trace = []

        for ch in input_string:
            if ch not in self.INPUT_ALPHABET:
                reason = f"Invalid symbol, {ch} is not in the alphabet."
                return (input_string, "REJECT", reason, trace)
            
        tape = list(input_string) if input_string else [self.BLANK]
        head = 0
        state = self.start_state
        reason = ""

        trace.append(self._format_config(tape, head, state))

        # run until machine enters either the accept or reject state
        while state not in (self.accept_state, self.reject_state):
            current_symbol = tape[head]
            next_state, write_symbol, direction = self.delta[(state, current_symbol)]

            # determine reason whenever transitioning to the reject state
            if next_state == self.reject_state:
                expected = self.EXPECTED_COMPLEMENT.get(state)
                if current_symbol == self.BLANK:
                    reason = "Odd length, middle base has no complement"
                elif expected:
                    reason = f"Unpaired base: expected complement '{expected}', found '{current_symbol}'"
                    if len(input_string) % 2 != 0:
                        reason += " (odd length)"
                else:
                    reason = f"No valid transition from ({state}, '{current_symbol}')"

            # rewrite the current tape cell and update state
            tape[head] = write_symbol
            state = next_state

            # move the tape head, dynamically extend the tape with blanks if more space is needed
            if direction == "R":
                head += 1
                if head == len(tape):
                    tape.append(self.BLANK)
            elif direction == "L":
                if head == 0:
                    tape.insert(0, self.BLANK)
                else:
                    head -= 1

            trace.append(self._format_config(tape, head, state))

        if state == self.accept_state:
            output = "ACCEPT"
            reason = (
                "Empty strand"
                if input_string == ""
                else "Valid complementary palindrome"
            )
        else:
            output = "REJECT"

        return (input_string, output, reason, trace)

def main():
    tm = DNAPalindromeTM()

    test_cases = [
        ("AT", "ACCEPT"),
        ("GC", "ACCEPT"),
        ("AA", "REJECT"),
        ("ACGT", "ACCEPT"),
        ("ATAT", "ACCEPT"),
        ("GCGC", "ACCEPT"),
        ("AACCGGTT", "ACCEPT"),
        ("ATCGCGAT", "ACCEPT"),
        ("ATCGATCG", "REJECT"),
        ("ATTA", "REJECT"),
        ("ACGTA", "REJECT"),
        ("", "ACCEPT"),
    ]

    outputLines = []
    passed = 0

    for idx, (dna, expected) in enumerate(test_cases, start=1):
        inp, result, reason, trace = tm.run(dna)
        assert result == expected, f"Test {idx} failed, result = {result}. Expected = {expected}"
        passed += 1

        outputLines.append(f"=== Test {idx:02d}: Input = '{dna}' (Expected: {expected}) ===")
        for step_num, config in enumerate(trace):
            outputLines.append(f" Step {step_num:02d}: {config}")
        outputLines.append(f" ({inp!r}, {result}, {reason})\n")

    outputLines.append(f"All {passed}/{len(test_cases)} test cases have passed.")

    fullOutput = "\n".join(outputLines)
    print(fullOutput)

    with open("output-Bina-Madderom-Sauter.txt", "w", encoding="utf-8") as f:
        f.write(fullOutput + "\n")

if __name__ == "__main__":
    main()