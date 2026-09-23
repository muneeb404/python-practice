# ============================================
# RECURSION DEMO — Factorial with visual trace
# ============================================

def factorial(n, depth=0):
    """
    Calculates n! (factorial) recursively.
    'depth' is just used to indent print statements,
    so we can visually see how deep we are in the recursion.
    """
    indent = "  " * depth   # creates indentation based on recursion depth

    # ---- CALLING PHASE (going deeper) ----
    print(f"{indent}-> Called factorial({n})")

    # BASE CASE: stops the recursion from going infinite
    if n == 0 or n == 1:
        print(f"{indent}   Base case reached! factorial({n}) = 1")
        return 1

    # RECURSIVE CASE: function calls itself with a smaller value
    # Execution PAUSES here until factorial(n-1) fully returns
    result = n * factorial(n - 1, depth + 1)

    # ---- RETURNING/BACKTRACKING PHASE (coming back up) ----
    print(f"{indent}<- Returning factorial({n}) = {n} * factorial({n-1}) = {result}")

    return result


print("===== Factorial(5) =====")
final_answer = factorial(5)
print(f"\nFinal Answer: 5! = {final_answer}")

