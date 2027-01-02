# Imports Python's built-in 're' (Regular Expressions) module to search for text patterns (like IP addresses).
import re

# Imports Python's built-in 'ipaddress' module to double-check that matched strings are real, valid IP addresses.
import ipaddress

# Imports 'Counter' from the 'collections' module to easily count how many times each IP appears in a list.
from collections import Counter


# Defines a function named 'ip_extract' that takes one input parameter: the path to the log file ('log_file').
def ip_extract(log_file):
    # Opens the log file in read mode ('r') using UTF-8 text encoding; 'with' automatically closes the file when done.
    with open(log_file, 'r', encoding='utf-8') as f:
        # Reads the entire contents of the file into a single string variable named 'file'.
        file = f.read()

    # Uses regex to find all substrings matching an IPv4 pattern (four numbers from 0–255 separated by dots) and saves them in a list.
    # Breakdown of the regex:
    #   \b                      -> Word boundary (stops it from matching inside longer numbers like 1234.1.1.1)
    #   (?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9]) -> Matches a single octet from 0 to 255
    #   \.                      -> Matches a literal dot '.'
    #   (?: ... \.){3}          -> Repeats "octet + dot" exactly 3 times (e.g., "192.168.1.")
    #   (?: ... )               -> Matches the 4th and final octet (e.g., "1")
    #   \b                      -> Ending word boundary
    #   r'...'                  -> Raw string so Python doesn't treat backslashes (\b, \.) as escape characters.
    candidates = re.findall(r'\b(?:(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\b', file)

    # Creates an empty list to store only the IP addresses that pass validation. (Note: 'vaild_ips' is a small typo for 'valid_ips'.)
    vaild_ips = []

    # Loops through every potential IP string found by the regex, one by one.
    for ip in candidates:
        # Starts a 'try' block to safely test the IP without crashing the script if an invalid one slips through.
        try:
            # Tries to convert the string into an IPv4Address object; raises a ValueError if it isn't a valid IPv4 address.
            ipaddress.IPv4Address(ip)
            # If no error occurred above, adds the confirmed valid IP string to the 'vaild_ips' list.
            vaild_ips.append(ip)
        # Catches the ValueError exception if 'ip' fails validation.
        except ValueError:
            # Does nothing and simply skips the invalid IP, moving on to the next one in the loop.
            pass

    # Counter(vaild_ips) counts occurrences of each IP; .most_common() sorts them from highest count to lowest.
    # The loop unpacks each (IP, count) pair into the variables 'ip' and 'count'.
    for ip, count in Counter(vaild_ips).most_common():
        # Prints the IP left-aligned in a 16-character wide column (:<16), followed by two spaces and its count.
        print(f"{ip:<16}  Count:{count}")


# Calls the 'ip_extract' function with the file path to your auth log.
# The leading 'r' makes it a raw string so Windows backslashes (\) aren't treated as escape characters.
ip_extract(r'path/to/file')
