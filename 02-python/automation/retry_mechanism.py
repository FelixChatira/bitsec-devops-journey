attempt = 1
max_attempts = 5
database_online = False
while attempt <= max_attempts:
	print(f"Attempt {attempt}: Checking DB connection...")

	if attempt == 3:
		database_online = True

	if database_online:
		print("DB successfull connected!")
		break
	attempt += 1

if not database_online:
	print("DB connection failed!")
