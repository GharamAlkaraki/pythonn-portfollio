#username_policy
#GharamAlkaraki
# This checks if a username follows the length, first letter, and allowed characters policy 
MIN_LENGTH = 3
MAX_LENGTH = 12

def clean(username):
    """Return it stripped and in lowercase."""
    return username.strip().lower()

def bad_character(username):
    """Return the first character that is not a letter, a digit, or _."""
    for ch in username:
        if not (ch.isalpha() or ch.isdigit() or ch == "_"):
            return ch
    return ""

def policy_problem(username):
    """Return the FIRST problem: length, then first letter, then bad character."""
    if not (MIN_LENGTH <= len(username) <= MAX_LENGTH):
        return "length must be 3 to 12."
    if not username[0].isalpha():
        return "it must start with a letter."
    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."
    return ""

def main():
    raw = input("New username: ")
    username = clean(raw)
    problem = policy_problem(username)
    if problem == "":
        print(f"Accepted [{username}].")
    else:
        print(f"Rejected [{username}]: {problem}")

main()