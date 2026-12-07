import unittest
import tempfile
import os
from report_analyzer import (
	calculate_availability, 
	analyze_servers, 
	read_server_report, 
	generate_analysis_report
)
class TestAvailability(unittest.TestCase):
	def test_partial_availability(self):
		expected = 75.0
		actual = calculate_availability(3, 4)
		self.assertEqual(actual, expected)

	def test_full_availability(self):
		expected = 100.0
		actual = calculate_availability(4, 4)
		self.assertEqual(actual, expected)

	def test_zero_availability(self):
		expected = 0.0
		actual = calculate_availability(0, 4)
		self.assertEqual(actual, expected)

	def test_no_servers(self):
		expected = 0.0
		actual = calculate_availability(0, 0)
		self.assertEqual(actual, expected)

	def test_analyze_servers(self):
		server_records = [
   			 {"name": "web-server-01", "status": "online"},
   			 {"name": "app-server-01", "status": "offline"},
   			 {"name": "database-server-01", "status": "online"}
			]
		expected = (2, 1, ["app-server-01"])
		actual = analyze_servers(server_records)
		self.assertEqual(actual, expected)

	def test_no_server_records(self):
		server_records = []
		expected = (0, 0, [])
		actual = analyze_servers(server_records)
		self.assertEqual(expected, actual)

	def setUp(self):
		self.temp_file = tempfile.NamedTemporaryFile(mode="w", delete=False)
		self.temp_file_path = self.temp_file.name
		self.temp_file.close()

	def create_test_report(self):
		with open(self.temp_file_path, "w") as file:
			report_data = """Server: web-server-01
			Status: online
			Server: app-server-01
			Status: offline
			Server: database-server-01
			Status: online"""
			file.write(report_data)

	def test_read_server_report(self):
		self.create_test_report()
		actual = read_server_report(self.temp_file_path)
		expected = [
    			{"name": "web-server-01", "status": "online"},
    			{"name": "app-server-01", "status": "offline"},
    			{"name": "database-server-01", "status": "online"}
		]
		self.assertEqual(expected, actual)

	def tearDown(self):
		os.unlink(self.temp_file_path)

class TestReportGeneration(unittest.TestCase):
	def test_report_file_generation(self):
		with tempfile.TemporaryDirectory() as temp_dir:
			report_path = os.path.join(temp_dir, "test_report.txt")
			generate_analysis_report(
   				total_servers = 4, 
				online = 3, 
				offline = 1, 
				offline_names = ["database-server"], 
				availability = 75.0, 
				report_path = report_path
				)
			self.assertTrue(os.path.exists(report_path))
			with open(report_path, "r") as file:
				content = file.read()
			self.assertIn("Total server records: 4", content)
			self.assertIn("Server availability: 75.0%", content)
			self.assertIn("Number of offline servers: 1", content)
