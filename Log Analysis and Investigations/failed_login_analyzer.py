
import re # Brings the regular expression tools
from collections import Counter # Brings the tools to count the items in the list

def failed_login_analyzer(log_file): # Function for analysing the failed logins
    '''Finds all the failed login attempts in the log file'''

    failed_pattern = re.compile(r'FAILED LOGIN\s+user=(\S+)\s+ip=(\d{1,3}(?:\.\d{1,3}){3})', re.IGNORECASE) # Matches the pattern "FAILED LOGIN", username in group 1 and IP address in group 2.

    failed_by_user = Counter() # Creates an empty counter to track how many times each username failed
    failed_by_ip = Counter() # Creates an empty counter to track how many times each IP address failed
    total_failures = 0 # Creates a variable starting at 0 to count all the failed logins combined

    try: # Checks for file not found error
        with open(log_file, 'r', encoding='utf-8') as file: # Opens the file in read mode and closes it automatically when done
            for line in file: # Loops through every line
                match = failed_pattern.search(line) # Searches for the matching pattern in the current line

                if match: # if the matching the found 
                    username = match.group(1) # Takes the first captured piece in parentheses: username (\S+) 
                    ip_addr = match.group(2) # Takes the second captured ip address 

                    failed_by_user[username] += 1 # Adds 1 to the failed_by_user count for the specific username
                    failed_by_ip[ip_addr] += 1 # Adds 1 to the failed_by_ip count for specific ip address
                    total_failures += 1 # Adds 1 to total_failures of login attempts 

    except FileNotFoundError: # Runs if the file not found 
        print(f"[ERROR] File not found: {log_file}") # prints the error message
        return # Stops the function if the file was not found

    print('\n=== Failed Login Analysis Report ===') # Prints the title of report 
    print(f'Total Failed Logins: {total_failures}\n') # Prints the total failed 

    print('=== Top Users ===')
    for user, count in failed_by_user.most_common(5): # Sorts users by highest failed login counts
        print(f' User: {user:<15} | Failures: {count}') # Prints the username with the failed counts

    print('\n=== Top IP Addresses ===')
    for ip_addr, count in failed_by_ip.most_common(5): # Sorts IP addresses by highest failed login count
        print(f' IP: {ip_addr:<18} | Failures: {count}') # Prints the ip address with the failed counts 


if __name__ == "__main__": # Makes sure the code below only runs when you execute this script directly
    failed_login_analyzer(r'C:\Users\heyru\Downloads\Python for SOC Analyst\Log Analysis and investigation\IP Address Extractor\auth_log.txt') # Runs our function using a file path
