#bài 1

orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

total_revenue = 0
vip_order_count = 0
max_order = orders[0]
min_order = orders[0]
is_suspicious = False
suspicious_orders = []

for order in orders:
    price = order["price"]

    total_revenue += price
    
    if price >= 15000000:
        vip_order_count += 1
        
    if price > max_order["price"]:
        max_order = order
        
    if price < min_order["price"]:
        min_order = order
        
    if price > 50000000:
        is_suspicious = True
        suspicious_orders.append(order)

print(f"Tong doanh thu: {total_revenue:,} VND")
print(f"So don hang VIP (>= 15tr): {vip_order_count} don")
print(f"Don hang gia tri CAO NHAT: {max_order['id']} - {max_order['name']} ({max_order['price']:,} VND)")
print(f"Don hang gia tri THAP NHAT: {min_order['id']} - {min_order['name']} ({min_order['price']:,} VND)")

for so in suspicious_orders:
    print(f"CANH BAO RUI RO: Phat hien don {so['id']} co gia tri {so['price']:,} VND > 50tr!")

print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}")


#bai 2

students = [
    {"id": "SV01", "name": "  Nguyen Van An  ", "email": " an.nguyen@rikkei.edu.vn ", "phone": " 0987654321 "},
    {"id": "SV02", "name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"id": "SV03", "name": "Le Hoang Cuong", "email": "cuong@gmail.com", "phone": "09876abcde"},
    {"id": "SV04", "name": "Pham Minh Dung", "email": "dung@gmail.com", "phone": "0355667788"}
]

for student in students:
    name = student["name"].strip()
    email = student["email"].strip()
    phone = student["phone"].strip()
    
    is_email_valid = email.count("@") == 1 and (email.endswith(".com") or email.endswith(".edu.vn"))
    email_error = ""
    if not is_email_valid:
        if "@" not in email:
            email_error = "Thieu @"
        else:
            email_error = "Sai dinh dang duoi"
            
    # 3. Validate SĐT
    is_phone_valid = len(phone) == 10 and phone.startswith("0") and phone.isdigit()
    phone_error = ""
    if not is_phone_valid:
        if not phone.isdigit():
            phone_error = "SDT chua chu"
        elif not phone.startswith("0") or len(phone) != 10:
            phone_error = "Sai dinh dang so"
            

    if is_email_valid and is_phone_valid:
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> HO SO HOP LE")
    else:
        error_msg = email_error if not is_email_valid else phone_error
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE ({error_msg})")