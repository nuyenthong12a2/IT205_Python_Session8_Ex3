# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP1. Phân tích Input / Output cho từng chức năngChức năngInput (Kiểu dữ liệu)Output (Kiểu dữ liệu / Cách hiển thị)Chức năng 1- Tên người gửi (str)- SĐT người gửi (str)- Địa chỉ lấy (str)- Tên người nhận (str)- SĐT người nhận (str)- Địa chỉ giao (str)- Ghi chú (str)Chuẩn hóa trực tiếp và in thống kê ra màn hình:- Tên người gửi/nhận (strip, title)- Địa chỉ lấy/giao (strip)- Ghi chú (strip, len, số từ, lower, upper)Chức năng 2Mã đơn hàng nhập từ bàn phím (str)- Mã đơn hàng gốc (str)- Mã đơn hàng chuẩn hóa dạng GRAB-X-Y (str)Chức năng 3Kế thừa SĐT người gửi và người nhận đã nhập tại Chức năng 1- Nếu sai quy tắc (chữ, rỗng, không đủ 10 số): Báo lỗi tương ứng.- Nếu đúng: In SĐT dạng mặt nạ bảo mật: 098*****21.Chức năng 4- Từ khóa cần tìm (str)- Từ khóa thay thế (str)- Báo lỗi nếu chưa chạy Chức năng 1.- Trả ra số lần xuất hiện (int) và ghi chú mới sau khi thế.Chức năng 5Không cóIn "Thoát chương trình" và bẻ gãy vòng lặp (break).2. Đề xuất giải pháp kỹ thuật (Không dùng import & try-except)Bẫy lựa chọn Menu không phải là số (Bẫy 6): Tiếp nhận dữ liệu bằng một chuỗi tạm choice_input. Sử dụng choice_input.isdigit() để xác thực. Nếu chứa chữ, ký tự lạ hoặc số thập phân, nó sẽ trả về False $\rightarrow$ Thông báo lỗi và quay lại menu bằng lệnh continue.Ẩn số điện thoại bảo mật (Chức năng 3):Dùng vòng lặp for char in sdt: kết hợp char.isdigit() để sàng lọc ký tự chữ (Bẫy 2).Kiểm tra độ dài bằng len(sdt) != 10 (Bẫy 3).Để che số ở giữa, ta dùng kỹ thuật cắt chuỗi (string slicing): lấy 3 ký tự đầu sdt[:3], nối với chuỗi 5 dấu sao "*****", rồi nối tiếp với 2 ký tự cuối sdt[8:].Dọn dẹp khoảng trắng kép ở Mã đơn hàng (Chức năng 2): Vòng lặp while " " in order_code: sẽ liên tục biến đổi khoảng trắng giữa các từ thành dấu gạch ngang -, giải quyết triệt để trường hợp người dùng gõ nhiều khoảng cách liền nhau.


sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""

while True:
  
    print("\n" + "="*50)
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS")
    print("="*50)
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng (Bảo mật)")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú")
    print("5. Thoát chương trình")
    print("-"*50)
    
  
    choice_input = input("Vui lòng chọn chức năng (1-5): ").strip()
    
   
    if not choice_input.isdigit():
        print("❌ Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập một số nguyên từ 1 đến 5.")
        continue
        
   
    choice = int(choice_input)
    
   
    if choice < 1 or choice > 5:
        print(" Lỗi: Lựa chọn không nằm trong khoảng từ 1 đến 5. Vui lòng nhập lại.")
        continue

  
    if choice == 1:
     
        raw_sender_name = input("Nhập tên người gửi: ")
        raw_sender_phone = input("Nhập số điện thoại người gửi: ")
        raw_pickup_address = input("Nhập địa chỉ lấy hàng: ")
        raw_receiver_name = input("Nhập tên người nhận: ")
        raw_receiver_phone = input("Nhập số điện thoại người nhận: ")
        raw_delivery_address = input("Nhập địa chỉ giao hàng: ")
        raw_delivery_note = input("Nhập ghi chú giao hàng: ")
        
     
        if not raw_sender_name.strip():
            print(" Lỗi: Tên người gửi không được bỏ trống!")
            continue
        if not raw_sender_phone.strip():
            print(" Lỗi: Số điện thoại người gửi không được bỏ trống!")
            continue
        if not raw_pickup_address.strip():
            print(" Lỗi: Địa chỉ lấy hàng không được bỏ trống!")
            continue
        if not raw_receiver_name.strip():
            print(" Lỗi: Tên người nhận không được bỏ trống!")
            continue
        if not raw_receiver_phone.strip():
            print(" Lỗi: Số điện thoại người nhận không được bỏ trống!")
            continue
        if not raw_delivery_address.strip():
            print(" Lỗi: Địa chỉ giao hàng không được bỏ trống!")
            continue
        if not raw_delivery_note.strip():
            print(" Lỗi: Ghi chú giao hàng không được bỏ trống!")
            continue
            
       
        sender_name = raw_sender_name
        sender_phone = raw_sender_phone
        pickup_address = raw_pickup_address
        receiver_name = raw_receiver_name
        receiver_phone = raw_receiver_phone
        delivery_address = raw_delivery_address
        delivery_note = raw_delivery_note
        
        
        print("\n--- BÁO CÁO THỐNG KÊ ĐƠN HÀNG ---")
        print(f"+ Tên người gửi (Chuẩn hóa): '{sender_name.strip().title()}'")
        print(f"+ Tên người nhận (Chuẩn hóa): '{receiver_name.strip().title()}'")
        print(f"+ Địa chỉ lấy hàng (Chuẩn hóa): '{pickup_address.strip()}'")
        print(f"+ Địa chỉ giao hàng (Chuẩn hóa): '{delivery_address.strip()}'")
        print(f"+ Ghi chú giao hàng (Chuẩn hóa): '{delivery_note.strip()}'")
        print(f"+ Độ dài ghi chú giao hàng: {len(delivery_note)} ký tự")
        print(f"+ Số lượng từ trong ghi chú: {len(delivery_note.split())} từ")
        print(f"+ Ghi chú dạng CHỮ THƯỜNG: '{delivery_note.lower()}'")
        print(f"+ Ghi chú dạng CHỮ HOA: '{delivery_note.upper()}'")

   
    elif choice == 2:
        raw_order_code = input("Nhập mã đơn hàng cần chuẩn hóa: ")
        if not raw_order_code.strip():
            print("❌ Lỗi: Mã đơn hàng không được bỏ trống!")
            continue
            
        original_code = raw_order_code
        
        
        clean_code = original_code.strip().upper()
        
       
        while " " in clean_code:
            clean_code = clean_code.replace(" ", "-")
            
      
        if not clean_code.startswith("GRAB-"):
            normalized_code = "GRAB-" + clean_code
        else:
            normalized_code = clean_code
            
        print("\n--- CHUẨN HÓA MÃ ĐƠN HÀNG ---")
        print(f"Mã đơn hàng ban đầu: '{original_code}'")
        print(f"Mã đơn hàng sau khi chuẩn hóa: '{normalized_code}'")


    elif choice == 3:
      
        if not sender_phone or not receiver_phone:
            print("Thông báo: Vui lòng thực hiện Chức năng 1 để nhập thông tin đơn hàng trước!")
            continue
            
      
        phones_are_valid = True
        
      
        if len(sender_phone) != 10:
            print("❌ Lỗi SĐT người gửi: Số điện thoại phải có đúng 10 ký tự!")
            phones_are_valid = False
        else:
         
            for char in sender_phone:
                if not char.isdigit():
                    print("❌ Lỗi SĐT người gửi: Số điện thoại không hợp lệ (Chứa chữ hoặc ký tự lạ)!")
                    phones_are_valid = False
                    break
                    
      
        if len(receiver_phone) != 10:
            print("❌ Lỗi SĐT người nhận: Số điện thoại phải có đúng 10 ký tự!")
            phones_are_valid = False
        else:
            for char in receiver_phone:
                if not char.isdigit():
                    print("❌ Lỗi SĐT người nhận: Số điện thoại không hợp lệ (Chứa chữ hoặc ký tự lạ)!")
                    phones_are_valid = False
                    break

      
        if phones_are_valid:
            masked_sender = sender_phone[:3] + "*****" + sender_phone[8:]
            masked_receiver = receiver_phone[:3] + "*****" + receiver_phone[8:]
            
            print("\n--- ẨN THÔNG TIN SỐ ĐIỆN THOẠI (BẢO MẬT) ---")
            print(f"SĐT người gửi: {masked_sender}")
            print(f"SĐT người nhận: {masked_receiver}")

 
    elif choice == 4:
     
        if not delivery_note:
            print(" Lỗi: Chưa có ghi chú giao hàng để tìm kiếm! Vui lòng thực hiện Chức năng 1.")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
     
        if search_keyword in delivery_note:
            match_count = delivery_note.count(search_keyword)
            delivery_note = delivery_note.replace(search_keyword, replace_keyword)
            
            print("\n--- KẾT QUẢ TÌM KIẾM & THAY THẾ GHI CHÚ ---")
            print(f"Số lần xuất hiện của từ khóa: {match_count}")
            print(f"Ghi chú đơn hàng sau khi thay thế:\n'{delivery_note}'")
        else:
            print(f"Không tìm thấy từ khóa '{search_keyword}' trong ghi chú giao hàng.")

  
    elif choice == 5:
        print("\n Hệ thống Grab Express thông báo: Thoát chương trình thành công!")
        break