def check_disk_usage(used, total, threshold = 80):
	disk_usage = (used/total) * 100
	return disk_usage

usage = check_disk_usage(threshold = 80, total = 100, used = 85)

if usage > threshold:
	print(f"WARNING: Disk usage is high!\nDisk usage: {usage}%")
else:
	print(f"Disk usage is normal.\nDisk usage: {usage}%")
