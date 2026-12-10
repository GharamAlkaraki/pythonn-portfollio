#GharamAlkaraki
#port_book.py
#Looks up port numbers and lists the unknown ones
SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port):
    """Return the service name, or unknown. Use get()."""
    return SERVICES.get(port, "unknown")

def main():
    known = 0
    unknown = []
    while True:
        text = input("Port (or done): ")
        if text.strip().lower() == "done":
            break
        if not text.strip().isdigit():
            print("Not a number.")
            continue
        port = int(text)
        name = describe(port)
        print(f"{port}: {name}")
        if name == "unknown":
            unknown.append(port)
        else:
            known += 1
    print(f"Known: {known}, Unknown: {len(unknown)}")
    print(f"Unknown ports: {sorted(unknown)}")

main()