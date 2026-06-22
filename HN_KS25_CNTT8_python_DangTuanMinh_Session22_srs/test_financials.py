import unittest
from main import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):
    
    def test_empty_devices_list(self):
        self.assertEqual(calculate_energy_financials([]), (0.0, 0.0, 0.0))
        
    def test_financials_with_discount(self):
        # Dữ liệu dạng Dictionary có lượng tiêu thụ đạt 50,000 kWh (Nhận 3% chiết khấu)
        mock_devices = [
            {"id": "T1", "location": "Shop X", "old_index": 2000.0, "new_index": 52000.0, "status": "Normal"}
        ]
        total_kwh, discount_pct, final_cost = calculate_energy_financials(mock_devices)
        
        expected_cost = (50000 * 3000) * (1 - 0.03)
        self.assertEqual(total_kwh, 50000.0)
        self.assertEqual(discount_pct, 3.0)
        self.assertEqual(final_cost, expected_cost)

    def test_financials_no_discount(self):
        # Dữ liệu dạng Dictionary có lượng tiêu thụ dưới 50,000 kWh (Chiết khấu 0%)
        mock_devices = [
            {"id": "T2", "location": "Shop Y", "old_index": 0.0, "new_index": 45000.0, "status": "Normal"}
        ]
        total_kwh, discount_pct, final_cost = calculate_energy_financials(mock_devices)
        
        expected_cost = 45000 * 3000
        self.assertEqual(total_kwh, 45000.0)
        self.assertEqual(discount_pct, 0.0)
        self.assertEqual(final_cost, expected_cost)

if __name__ == '__main__':
    unittest.main()