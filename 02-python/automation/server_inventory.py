servers = [{"name": "web_server1", "port": 5000, "online": True},
	 {"name": "web_server2", "port": 5001, "online": False}
	]

for server in servers:
	if not server["online"]:
		print(f"Server: {server['name']} is OFFLINE\nPort: {server['port']}\nOnline: {server['online']}\n")
	else:
		print(f"Server: {server['name']} is ONLINE\nPort: {server['port']}\nOnline: {server['online']}\n")
