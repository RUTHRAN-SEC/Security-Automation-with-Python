import os # Brings in tools to communicate with the operating system
import requests # Brings in tools to make web requests

Nessus_url = "https://localhost:8834" # URL of the Nessus server in localhost
username = os.getenv("NESSUS_USERNAME") # Username for Nessus
password = os.getenv("NESSUS_PASSWORD") # Password for Nessus

login_response = requests.post( # Sends data to the Nessus server to log in 
    f"{Nessus_url}/session", # The login page address 
    json={"username": username, "password": password}, # The username and password to log in
    verify=False ) # This ignores the SSL certificate verification 

token = login_response.json()["token"] # Grab the tempory "VIP pass" token from the reply
headers = {"X-Cookie": f"token={token}"} # Formats that token so future requests prove who we are 

scan_id = 5 # Sets the ID number of the scan we want to check on
status_response = requests.get( # Asks the server for information (GET = read only)
    f"{Nessus_url}/scans/{scan_id}", # The web address for scan number 5
    headers=headers, # Includes our VIP pass token
    verify=False # Ignore SSL certificate verification
)

scan_status = status_response.json()["info"]["status"] # Digs into the server's reply to find the status word
print(f"Scan {scan_id} status: {scan_status}") # Displays the result on your screen
