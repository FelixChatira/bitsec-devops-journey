import os
from datetime import datetime
print(f"Directory: {os.getcwd()}")
print()
print(f"Operating system: {os.name}")
print()
print(f"Username: {os.getlogin()}")
print()
current_time = datetime.now()
print(f"Current date and time: {current_time}")
print(type(datetime.now()))

