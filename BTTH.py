class DoUong:
    def __init__(self, ma, ten, gia):
        self.ma = ma
        self.ten = ten
        self.__gia = gia                
        self.dang_ban = True               
    @property
    def gia(self):
        return self.__gia
    def doi_trang_thai(self):
        """Nếu Đang bán -> Ngừng bán và ngược lại"""
        self.dang_ban = not self.dang_ban

thuc_don = [
    DoUong("CF01", "Cà phê sữa", 35000),
    DoUong("TS01", "Trà sữa matcha", 45000),
    DoUong("TD01", "Trà đào cam sả", 40000)
]

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")
    
    lua_chon = input("Chọn chức năng (1-4): ").strip()
    
    if lua_chon == "1":
        print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")
        print(f"{'Mã món':<7} | {'Tên món':<18} | {'Giá bán':<7} | Trạng thái")
        print("-" * 52)
        
        for mon in thuc_don:
            trang_thai_chu = "Đang bán" if mon.dang_ban else "Ngừng bán"
            
            print(f"{mon.ma:<7} | {mon.ten:<18} | {mon.gia:<7} | {trang_thai_chu}")
            
    elif lua_chon == "2":
        ma_nhap = input("Nhập mã món: ").strip().upper() 
        
        ma_bi_trung = any(mon.ma == ma_nhap for mon in thuc_don)
        if ma_bi_trung:
            print(" Lỗi: Mã món đã tồn tại trong hệ thống!")
            continue
            
        ten_nhap = input("Nhập tên món: ").strip()
        try:
            gia_nhap = float(input("Nhập giá bán: "))
            if gia_nhap <= 0:
                print(" Lỗi: Giá bán không hợp lệ! (Phải lớn hơn 0)")
                continue
        except ValueError:
            print(" Lỗi: Giá bán nhập vào phải là một dãy số!")
            continue
            
        mon_moi = DoUong(ma_nhap, ten_nhap, gia_nhap)
        thuc_don.append(mon_moi)
        print(f" Thành công: Đã thêm món {ten_nhap} vào thực đơn!")
        
    elif lua_chon == "3":
        ma_nhap = input("Nhập mã món cần cập nhật: ").strip().upper()
        
        mon_tim_duoc = next((mon for mon in thuc_don if mon.ma == ma_nhap), None)
        
        if mon_tim_duoc:
            mon_tim_duoc.doi_trang_thai()
            
            trang_thai_chu = "Đang bán" if mon_tim_duoc.dang_ban else "Ngừng bán"
            print(f"\nĐã cập nhật trạng thái món {mon_tim_duoc.ma}.")
            print(f"Trạng thái hiện tại: {trang_thai_chu}")
        else:
            print(" Lỗi: Không tìm thấy món có mã này!")
            
    elif lua_chon == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
        break
        
    else:
        print(" Lựa chọn không hợp lệ, vui lòng nhập một số từ 1 đến 4.")
