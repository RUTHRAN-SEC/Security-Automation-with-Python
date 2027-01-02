# Imports Python's built-in 're' (Regular Expressions) module to search for matching log lines.
import re


# Defines a function named 'Success_login_tracker' that takes the path to the log file as its input.
def Success_login_tracker(log_file):
    # Opens the log file in read mode ('r') with UTF-8 encoding; 'with' automatically closes it when done.
    with open(log_file, 'r', encoding='utf-8') as f:
        # Reads the entire file content into a single string variable named 'file'.
        file = f.read()

    # Searches the text for successful SSH login lines and returns a list of (timestamp, user, ip) tuples.
    # Breakdown of the regex:
    #   (?P<timestamp>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}) -> Named group 'timestamp': matches syslog dates like "Jan 02 13:15:40"
    #                                                     (\w{3} = 3-letter month, \s+ = spaces, \d+ = day, HH:MM:SS = time)
    #   .*?                                            -> Lazily matches any characters between the timestamp and "Accepted"
    #   Accepted (?:password|publickey) for            -> Matches either "Accepted password for " or "Accepted publickey for "
    #                                                     ('?:' makes it a non-capturing group so it isn't returned in the tuple)
    #   (?P<user>\S+)                                  -> Named group 'user': matches one or more non-whitespace characters (username)
    #    from                                          -> Matches the literal text " from "
    #   (?P<ip>\d{1,3}(?:\.\d{1,3}){3})                -> Named group 'ip': matches an IPv4-shaped address (e.g., 192.168.1.10)
    #   re.IGNORECASE                                  -> Makes the match case-insensitive
    events = re.findall(r'(?P<timestamp>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}).*?Accepted (?:password|publickey) for (?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})', file, re.IGNORECASE)

    # Prints the total number of successful login matches found, followed by a blank line ('\n').
    print(f'Total successful logins {len(events)}\n')

    # Prints the column headers.
    # (Bug note: ':<22' and ':<12' are INSIDE the single quotes, so Python prints them literally as text
    #  instead of aligning the columns. It should be: f"{'Timestamp':<22}  {'User':<12} {'Source ip'}")
    print(f"{'Timestamp : <22'} {'User: <12'} {'Source ip'}  ")

    # Loops through every (time, user, ip) tuple stored in 'events'.
    for time, user, ip in events:
        # Prints the timestamp (left-aligned in 22 chars), username (left-aligned in 12 chars), and source IP.
        print(f'{time: <22}  {user: <12} {ip}')


# Calls 'Success_login_tracker' with the Windows path to your auth log.
# The leading 'r' creates a raw string so backslashes (\) are treated literally.
Success_login_tracker(r'path\to\file')
