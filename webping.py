import subprocess
import pyfiglet 
text=pyfiglet.figlet_format("Website Ping Tool")
print(text)
print("Enter a website URL to ping (e.g., www.example.com): ")
url = input().strip()
subprocess.call("ping " + url, shell=True)
# This script uses the subprocess module to ping a user-specified website URL.
# It also uses the pyfiglet module to display a stylized title in the console.
# Make sure to have pyfiglet installed: pip install pyfiglet
# Note: The ping command may vary between operating systems (e.g., Windows uses 'ping -n', Linux/Mac uses 'ping -c').

