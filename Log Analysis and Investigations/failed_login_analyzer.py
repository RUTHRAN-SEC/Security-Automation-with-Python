# Imports Python's built-in 're' (Regular Expressions) module to search for matching log lines.
import re

# Imports 'Counter' from 'collections' to count how many times each username and IP address appears.
from collections import Counter


# Defines a function named 'fail_analyzer' that takes the path to the log file as its input.
def fail_analyzer(log_file):
    # Opens the log file in read mode ('r') with UTF-8 encoding; 'with' closes it automatically afterward.
    with open(log_file, 'r', encoding='utf-8') as f:
        # Reads the entire file content into a single string variable named 'file'.
        file = f.read()

    # Searches the text for SSH failed password lines and returns a list of (user, ip) tuples.
    # Breakdown of the regex:
    #   Failed password for      -> Matches the literal text in SSH auth logs
    #   (?:invalid user )?       -> Optionally matches "invalid user " (the '?' makes this group optional; '?:' means don't capture it)
    #   (?P<user>\S+)            -> Named group 'user': matches one or more non-whitespace characters (the username)
    #    from                    -> Matches the literal word " from "
    #   (?P<ip>\d{1,3}(?:\.\d{1,3}){3}) -> Named group 'ip': matches an IPv4-shaped pattern (1–3 digits, then three ".digits" groups)
    #   re.IGNORECASE            -> Makes the match case-insensitive (matches "Failed", "failed", etc.)
    candidates = re.findall(r'Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})', file, re.IGNORECASE)

    # Loops through every (user, ip) pair in 'candidates' and counts how many times each 'user' appears.
    users = Counter(user for user, ip in candidates)

    # Loops through every (user, ip) pair in 'candidates' and counts how many times each 'ip' appears.
    ips = Counter(ip for user, ip in candidates)

    # Prints the total number of failed login matches found, followed by a blank line ('\n').
    print(f'total Failed login: {len(candidates)}\n')

    # Prints a section header for targeted usernames.
    print('Top Targeted Users:')
    # Loops through the 'users' Counter sorted from highest count to lowest.
    # (Minor quirk: naming the loop variable 'users' overwrites the 'users' Counter object; 'user' is cleaner.)
    for users, count in users.most_common():
        # Prints the username left-aligned in a 12-character column (:<12), followed by its failure count.
        print(f' {users:<12} Failures: {count}')

    # Prints a blank line ('\n') and a section header for source IP addresses.
    print('\nTop Source IPs:')
    # Loops through the 'ips' Counter sorted from highest count to lowest.
    # (Minor quirk: 'ips' is already a Counter, so Counter(ips) is redundant—you can just use ips.most_common().
    #  Also, naming the loop variable 'ips' overwrites the 'ips' Counter object; 'ip' is cleaner.)
    for ips, count in Counter(ips).most_common():
        # Prints the IP address left-aligned in a 16-character column (:<16), followed by its failure count.
        print(f' {ips:<16} failures:{count}')


# Calls 'fail_analyzer' with the Windows path to your auth log.
# The leading 'r' creates a raw string so backslashes (\) are treated literally.
fail_analyzer(r'C:\Users\heyru\Downloads\Python for SOC Analyst\Log Analysis and investigation\IP Address Extractor\auth_log.txt')
