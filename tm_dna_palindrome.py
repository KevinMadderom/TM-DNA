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
    COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G"}

    def __init__(self):
        self.start_state = "q0"
        self.accept_state = "q_accept"
        self.reject_state = "q_reject"
        self.delta = self._build_transitions()

    def _build_transitions(self):
        pass

    def _format_config(self):
        pass

    def run(self):
        pass

    

def main():
    pass


if __name__ == "__main__":
    main()