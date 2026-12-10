#GharamAlkaraki
#ioc_tracker.py
#Tracks failed logins and suspicious IPs from a menu


"""Track indicators of compromise (IOCs) in a login log."""
ALERT_LIMIT = 3
LOG = [("09:01", "OK", "sara", "192.0.2.7"),
       ("09:02", "FAILED", "admin", "192.0.2.7"),
       ("09:03", "FAILED", "root", "192.0.2.7"),
       ("09:04", "FAILED", "admin", "203.0.113.9"),
       ("09:05", "OK", "omar", "198.51.100.4"),
       ("09:06", "FAILED", "adele", "198.51.100.4"),
       ("09:07", "FAILED", "sara", "198.51.100.4"),
       ("09:08", "OK", "lina", "192.0.2.7"),
       ("09:09", "FAILED", "root", "203.0.113.9"),
       ("09:10", "FAILED", "guest", "198.51.100.4")]
BLOCKLIST = ("203.0.113.9", "198.51.100.66")
watchlist = set()

def failed_events():
    """The FAILED tuples of LOG."""
    return [e for e in LOG if e[1] == "FAILED"]

def count_by_ip(events):
    """IP -> number of events."""
    counts = {}
    for e in events:
        counts[e[3]] = counts.get(e[3], 0) + 1
    return counts

def users_of_ip(events):
    """The user names in events."""
    return {e[2] for e in events}

def group_by_user(events):
    """User -> list of IPs."""
    grouped = {}
    for e in events:
        grouped.setdefault(e[2], []).append(e[3])
    return grouped

def top_ip(counts):
    """The IP with the largest count (sorted order; first wins on a tie)."""
    best_ip = None
    best_n = -1
    for ip in sorted(counts):
        if counts[ip] > best_n:
            best_ip, best_n = ip, counts[ip]
    return (best_ip, best_n)

def show_summary():
    """Menu 1: show total failures per IP or ALERT at ALERT_LIMIT or more, then Top."""
    failed = failed_events()
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len({e[3] for e in LOG})}")
    print("Users with failures:", ", ".join(sorted(users_of_ip(failed))))

def show_count():
    """Menu 2: show total failures per IP or ALERT at ALERT_LIMIT or more, then Top."""
    counts = count_by_ip(failed_events())
    for ip, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        suffix = " ALERT" if n >= ALERT_LIMIT else ""
        print(f"{ip}: {n}{suffix}")
    ip, n = top_ip(counts)
    print(f"Top: {ip} ({n})")

def show_user(user):
    """Menu 3: one user's failures and IPs."""
    user = user.strip().lower()
    grouped = group_by_user(failed_events())
    if user not in grouped:
        print(f"No failures for {user}.")
        return
    ips = sorted(set(grouped[user]))
    print(f"{user}: {len(grouped[user])} failures from {', '.join(ips)}")

def show_blocked():
    """Menu 4: block-listed IPs seen in LOG."""
    seen = {e[3] for e in LOG}
    found = [ip for ip in BLOCKLIST if ip in seen]
    print("Block-listed IPs seen:", ", ".join(found))

def watch(ip):
    """Menu 5: add to watchlist (or Already watched.), then the watchlist, the menu."""
    ip = ip.strip()
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        n = sum(1 for e in LOG if e[3] == ip)
        print(f"Watching {ip}: {n} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))

def show_menu():
    """Show the menu once."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")

def main():
    show_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        if choice == "q":
            print("Bye.")
            break
        elif choice == "1":
            show_summary()
        elif choice == "2":
            show_count()
        elif choice == "3":
            show_user(input("User: "))
        elif choice == "4":
            show_blocked()
        elif choice == "5":
            watch(input("IP: "))
        else:
            print("Unknown choice.")

main()