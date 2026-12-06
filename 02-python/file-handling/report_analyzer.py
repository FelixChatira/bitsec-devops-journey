from datetime import datetime
with open("reports/server/daily/server_report.txt", "r") as file:
	content = file.readlines()
	servers = []
	statuses = []
	server_records = []
	online_servers = 0
	offline_servers = 0
	offline_server_names = []
	for line in content:
		new_line = line.strip()
		if new_line.startswith("Server:"):
			server_name = new_line.split(":")
			new_server = server_name[1].strip()
			servers.append(new_server)
		if new_line.startswith("Status:"):
			status_name = new_line.split(":")
			new_status = status_name[1].strip()
			statuses.append(new_status)
	for (server, status) in zip(servers, statuses):
		name_status = {"name": server, "status": status}
		server_records.append(name_status)
	for server in server_records:
		if server["status"] == "online":
			online_servers += 1
		else:
			offline_servers += 1
		if server["status"] == "offline":
			offline_server = server["name"]
			offline_server_names.append(offline_server)
			
total_servers = len(server_records)
availability =0
if total_servers > 0:
	availability = online_servers / total_servers * 100
else:
	print("No running servers detected!")
print(f"Servers: {servers}")
print(f"Status: {statuses}")
print(f"servers = {server_records}")
print(f"Total server records: {total_servers}")
print(f"Online servers: {online_servers}")
print(f"Offline servers: {offline_servers} : {offline_server_names}")
print(f"Server availability = {availability}%")
current_time = datetime.now().strftime("%H:%M:%S %Y-%m-%d")
with open("reports/server/analysis/analysis_report.txt", "w") as file:
	file.write("BitSec Server Monitoring Report\n")
	file.write("===============================\n")
	file.write(f"This report was generated at {current_time}\n")
	file.write(f"Total server records: {total_servers}\n")
	file.write(f"Number of online servers: {online_servers}\n")
	file.write(f"Number of offline servers: {offline_servers}\n")
	file.write(f"Offline servers: {offline_server_names}\n")
	file.write(f"Server availability: {availability}%\n")
	file.write("========= END OF REPORT =======\n")
