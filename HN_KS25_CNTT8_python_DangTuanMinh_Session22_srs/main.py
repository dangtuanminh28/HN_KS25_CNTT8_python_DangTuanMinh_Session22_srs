import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

# 2.1. Chức năng 1: Xem danh sách thiết bị giám sát
def view_devices(devices):
    if not devices:
        print("Danh sách rỗng!")
        return
    
    print(f"{'ID':<6} {'Vị trí':<12} {'Cũ':>8} {'Mới':>8} {'TT':<10}")
    print("-" * 48)
    for d in devices:
        print(f"{d['id']:<6} {d['location']:<12} {d['old_index']:>8.0f} {d['new_index']:>8.0f} {d['status']:<10}")

# 2.2. Chức năng 2: Cập nhật chỉ số điện tiêu thụ
def update_indices(devices):
    logger.debug("Đang thực hiện chức năng cập nhật chỉ số điện.")
    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip().upper()
    
    # Vòng lặp for cơ bản để tìm kiếm thiết bị trong danh sách
    device = None
    for d in devices:
        if d['id'] == device_id:
            device = d
            break
            
    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    # Nhập và kiểm tra chỉ số cũ
    while True:
        try:
            old_val = float(input("Nhập chỉ số cũ: "))
            if old_val < 0:
                print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            break
        except ValueError:
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ!")

    # Nhập và kiểm tra chỉ số mới
    while True:
        try:
            new_val = float(input("Nhập chỉ số mới: "))
            if new_val < 0:
                print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            if new_val < old_val:
                print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            break
        except ValueError:
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ!")

    # Cập nhật trực tiếp vào Dictionary
    device['old_index'] = old_val
    device['new_index'] = new_val
    print(f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}")

# 2.3. Chức năng 3: Kích hoạt trạng thái cảnh báo quá tải
def trigger_overload_alert(devices):
    logger.debug("Đang thực hiện chức năng kích hoạt trạng thái cảnh báo quá tải.")
    device_id = input("Nhập mã thiết bị cần cập nhật trạng thái: ").strip().upper()
    
    # Vòng lặp tìm kiếm thiết bị
    device = None
    for d in devices:
        if d['id'] == device_id:
            device = d
            break
            
    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    
    if device['status'] == "Overload":
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return
    
    consumption = device['new_index'] - device['old_index']
    if consumption > 5000:
        device['status'] = "Overload"
        print(f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD.")
    else:
        print(f"[Thông báo]: Thiết bị {device_id} có lượng tiêu thụ {consumption} kWh (Dưới ngưỡng 5,000 kWh), giữ trạng thái Normal.")

# 2.4. Chức năng 4: Tính tổng lượng điện & Chi phí năng lượng
def calculate_energy_financials(devices):
    if not devices:
        return (0.0, 0.0, 0.0)
    
    total_kwh = sum(d['new_index'] - d['old_index'] for d in devices)
    base_price = 3000
    total_cost_before_discount = total_kwh * base_price
    
    if total_kwh >= 50000:
        discount_rate = 0.03
    else:
        discount_rate = 0.0
        
    total_cost_after_discount = total_cost_before_discount * (1 - discount_rate)
    
    return (total_kwh, discount_rate * 100, total_cost_after_discount)

def main():
    devices_list = [
        {"id": "D001", "location": "Phòng A", "old_index": 1200.0, "new_index": 1580.0, "status": "Normal"},
        {"id": "D002", "location": "Phòng B", "old_index": 3400.0, "new_index": 8600.0, "status": "Overload"},
        {"id": "D003", "location": "Kho C", "old_index": 800.0, "new_index": 1050.0, "status": "Normal"}
    ]
    
    while True:
        print("\n---- SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ----")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        
        choice = input("Mời chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            view_devices(devices_list)
        elif choice == '2':
            update_indices(devices_list)
        elif choice == '3':
            trigger_overload_alert(devices_list)
        elif choice == '4':
            total_kwh, discount, total_money = calculate_energy_financials(devices_list)
            print(f"\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
            print(f"Tổng lượng điện tiêu thụ toàn nhà máy: {total_kwh:,.1f} kWh")
            print(f"Tỷ lệ chiết khấu áp dụng: {discount}%")
            print(f"Tổng tiền điện sau chiết khấu: {total_money:,.0f} VND")
        elif choice == '5':
            print("Đang thoát chương trình. Tạm biệt!")
            break
        else:
            print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")

if __name__ == "__main__":
    main()