import os
from datetime import datetime

os.makedirs("reports/server/daily", exist_ok=True)
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("reports/server/daily/server_report.txt", "a") as file:
	file.write("=================================\n")
	file.write("BitSec Server Monitoring Report\n")
	file.write(f"Timestamp: {current_time}\n")
	file.write("Server: web-server-01\n")
	file.write("Status: online\n")
	file.write("=================================")
print("SUCCESS: Server report generated.\n")
