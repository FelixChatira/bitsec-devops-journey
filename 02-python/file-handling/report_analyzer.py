from datetime import datetime

def read_server_report(file_path="reports/server/daily/server_report.txt"):
	with open(file_path, "r") as file:
		content = file.readlines()
		servers = []
		statuses = []
		server_records = []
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
	return server_records
def analyze_servers(server_records):
	online_servers = 0
	offline_servers = 0
	offline_server_names = []
	for server in server_records:
		if server["status"] == "online":
			online_servers += 1
		elif server["status"] == "offline":
			offline_servers += 1
			offline_server = server["name"]
			offline_server_names.append(offline_server)
	return online_servers, offline_servers, offline_server_names
def calculate_availability(online, total_servers):
	availability = 120
	if total_servers > 0:
		availability = online / total_servers * 100
	else:
		return 0
	return availability
def generate_analysis_report(total_servers, online, offline, offline_names, availability, report_path):
	current_time = datetime.now().strftime("%H:%M:%S %Y-%m-%d")
	with open(report_path, "w") as file:
		file.write("BitSec Server Monitoring Report\n")
		file.write("===============================\n")
		file.write(f"This report was generated at {current_time}\n")
		file.write(f"Total server records: {total_servers}\n")
		file.write(f"Number of online servers: {online}\n")
		file.write(f"Number of offline servers: {offline}\n")
		file.write(f"Offline servers: {offline_names}\n")
		file.write(f"Server availability: {availability}%\n")
		file.write("========= END OF REPORT =======\n")
def main():
	server_records = read_server_report()
	total_servers = len(server_records)
	online, offline, offline_names = analyze_servers(server_records)
	availability = calculate_availability(online, total_servers)
	generate_analysis_report(total_servers, online,
	offline, offline_names, availability, 
	"reports/server/analysis/analysis_report.txt")
	print("============================")
	print("Report successfully created!")
	print("============================")

if __name__ == "__main__":
	main()
