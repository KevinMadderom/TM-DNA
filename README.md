# TM-Madderom-Bina-Sauter: Turing Machine for DNA Complementary Palindrome Recognition
CSCI 435: Formal Languages and Automata, Fall 2026

## Team
- Kevin Madderom
- Benjamin Bina
- Madalynn Sauter

## Description
A Python simulator for a deterministic, single-tape Turing machine (`DNAPalindromeTM`) that decides whether a DNA strand w over Σ = {A, T, G, C} is a complementary palindrome, i.e. w = (w^c)^R, where A pairs with T and G pairs with C.

The simulator:
- places the input DNA string on the tape
- simulates head movement, state transitions and tape rewrites step by step
- prints each step as a configuration, e.g. `a1a2a3q2a4a5` (state `q2`, tape `a1a2a3a4a5`,head on `a4`)
- reports ACCEPT or REJECT with the reason for rejection

### Machine details 
| Item | Value |
|------|-------|
| Input alphabet Σ | `A`, `T`, `G`, `C` |
| Tape alphabet Γ | `A`, `T`, `G`, `C`, `X` (marker), `_` (blank) |
| Start state | `q0` |
| Accept state | `q10` |
| Reject state | `q11` |
| Number of states | 12 (including the reject state) |

## Requirements
- Python 3.8 or higher

## Output
- Results of the 12 test strings are written to `output-Madderom-Bina-Sauter.txt` in the format `(Input_string, Output, Reason)`

## How to Run
- Clone or unzip project folder and navigate to it:
    cd TM-DNA-Palindrome

- python tm_dna_palindrome.py to run