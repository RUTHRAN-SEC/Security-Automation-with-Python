
import re # Brings the regular expression 
import ipaddress # Brings in the tools to check the IP addresses are real
from collections import Counter # Brings the shortcut tools to count the items in a list

def extract_ip_addresses(log_file): # Creating a function to extract IP Addresses 
    
    '''Extracts and counts the valid IP addresses from the log file'''
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b') # Searches for the patterns for extracting IP addresses
    found_ips = [] # Empty list for storing the valid IP addresses

    try: # Created for missing file error
        with open(log_file, 'r', encoding='utf-8') as file: # Opens the file in read mode and closes it automatically when done
             for line in file: # Loops through the file one line at a time
                 ip_addresses = ip_pattern.findall(line) # Finds every string on this line that matches our IP patterns
                 for ip in ip_addresses: # Loops through each potential IP to check if it is valid
                     try: # Created for finding only valid IP addresses
                         ipaddress.IPv4Address(ip) # Checks if the IP is valid
                         found_ips.append(ip) # Adds the valid IP addresses to the found_ips empty list
                     except ipaddress.AddressValueError: # Runs if the IP address is invalid
                         continue # Skips the invalid IP and moves to next candidate

    except FileNotFoundError: # Runs if the file is missing or invalid file path is given
        print(f'[ERROR] File not Found: {log_file}') # Error message if the file path is invalid or missing
        return # Stops the function early

    ip_counts = Counter(found_ips) # Counts how many times each unique IP appears in the list

    print('===== IPv4 Extraction Report =====') # Title of the report
    print(f'Total valid IPs found: {len(found_ips)}') # Tells total number of IP addresses including duplicates
    print(f'Unique IPs found     : {len(ip_counts)}\n') # Tells the number of unique IP addresses

    print('===== Top 5 IP Addresses =====') # Displays the most frequently occurring IP addresses

    sorted_ips = sorted(ip_counts.items(), key=lambda item: (-item[1], item[0])) # Sorts by highest count first, then IP address alphabetically

    for ip, count in sorted_ips[:5]: # Loops through the top 5 IP addresses
        print(f' IP: {ip:<16} | Count: {count}') # Prints the IP on the left and its count on the right

if __name__ == "__main__": # Makes sure the code below only runs when you execute this script directly
    extract_ip_addresses(r'path/to/file') # Runs our function using a file path
