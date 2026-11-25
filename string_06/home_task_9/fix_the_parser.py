#fix_the_parser
#GharamAlkaraki
#parses one log line to get the time, user, failed status, and masked user

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"

def get_time(line):
    """Return the time: the first 5 characters."""
    # semantic error
    return line[0:5]

def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    # semantic erorr
    user = user.lower()
    return user

def is_failed(line):
    """Return True if the line reports a failed login."""
    # semantic error
    return "FAILED" in line

def hide_first(user):
    """Return user with its first letter replaced by *."""
    # runtime error
    return "*" + user[1:]

print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime: str has no .len() method, use len(LINE)
print(f"Length: {len(LINE)}")