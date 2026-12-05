def calculate_disk_usage(used, total):
	disk_usage = (used/total) * 100
	return disk_usage
def check_disk_usage(used, total, threshold = 70):
	percentage = calculate_disk_usage(used, total)
	if percentage > threshold:
		print(f"WARNING: Disk usage: {percentage}%")
	else:
		print("Disk usage normal")
check_disk_usage(65, 100, 80)
check_disk_usage(85, 100, 70)
check_disk_usage(95, 100, 98)
