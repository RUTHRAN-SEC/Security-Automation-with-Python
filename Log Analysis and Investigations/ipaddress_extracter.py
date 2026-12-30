import re # Brings the regular expression 
import ipaddress # Brings in the tools to check the ip address are real
from collections import Counter # Brings the shortcut tools to count the items in a list

def extract_ip_addresses(log_file): # creating a function to extract IP Addresses 
    
    '''Extarcts and counts the vaild IP adress form the log file'''
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b') # Search for the patterns for extracting IP address
    found_ips = [] # Empty list for storing the vaild IP address

    try: # Created for missing file error
        with open(log_file , 'r' , encoding='utf-8') as file: # Opens the file in read mode and closes it automatically when done
             for line in file: # Loops thourgh the file one line at a time
                 ip_address = ip_pattern.findall(line) # Finds every string on this line that matches our IP patterns
                 for ip in ip_address: # loops through each potential IP is vaild 
                     try: # Created for finding only vaild ip address
                         ipaddress.IPv4Address(ip) # Checks if the IP is real
                         found_ips.append(ip) # Adds the vaild ip addresses to the found_ips empty list
                     except ipaddress.AddressValueError: # Runs if the ip address is invaild
                         continue # skips the invaild ip and moves to next candidate
    except FileNotFoundError: # Runs if the file is missing or invaild file path is given
        print(f'[ERROR] File not Found: {log_file}') # Error message if the file path is invaild or missing
        return # stops the function early

    ip_counts = Counter(found_ips) # counts how many times the unique IP appears in the list

    print('===== IPv4 Extraction Report =====') # title of the report
    print(f'Total vaild IPs found: {len(found_ips)}') # tells total number of ip addresses including the deplicates  
    print(f'Unique IPs found     : {len(ip_counts)}\n') # tells the unique ip addresses

    for ip, count in ip_counts.most_common(): # loops through each ip and its count, sorted form high to low
        print(f' IP: {ip:<16} | Count: {count}') # prints the ip in left and its count in left

if __name__ == "__main__": # make sure the code below only runs when you execute this script directly 
    extract_ip_addresses(r'C:\Users\heyru\Downloads\Python for SOC Analyst\Log Analysis and investigation\IP Address Extractor\auth_log.txt') # Runs our functions using a file path 
