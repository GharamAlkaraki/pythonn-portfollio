#ip_check
#GharamAlkaraki
#This program checks if an IPv4 address is valid or prints the first problem

def is_valid_part(part):
    """Return True if part has only digits and its value is 255 or less."""
    return part.isdigit() and int(part) <= 255

def ip_problem(address):
    """Return the FIRST problem, or "" if valid."""
    if address.count(".") != 3:
        return "it needs exactly 3 dots."
    for part in address.split("."):
        if part == "":
            return "a part is empty."
        if not is_valid_part(part):
            return f"{part} is not a number from 0 to 255."
    return ""

def main():
    address = input("IPv4 address: ").strip()
    problem = ip_problem(address)
    if problem == "":
        print(f"{address} is valid.")
    else:
        print(f"Invalid: {problem}")

main()