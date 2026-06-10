import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]

def find_ticket_by_id(tickets, ticket_id):
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            return ticket
    return None


def calculate_total_revenue(ticket_list):
    total = 0.0
    for ticket in ticket_list:
        try:
            if ticket["status"] == "Booked":
                total += ticket["price"]
        except KeyError as error:
            logging.error(
                "Missing key while calculating revenue: %s",
                error
            )
            return 0.0
    return total

def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
    print("--- DANH SÁCH VÉ ---")
    print("Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)
    for ticket in tickets:
        try:
            ticket_id = ticket["ticket_id"]
            buyer_name = ticket["buyer_name"]
            price = ticket["price"]
            status = ticket["status"]
            seat = ticket["seat"]
            seat_display = f"{seat[0]}-{seat[1]}"

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket_id:<6} | "
                f"{buyer_name:<18} | "
                f"{price:<7} | "
                f"{seat_display:<9} | "
                f"{status}"
            )
        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error("Missing key while displaying ticket: %s",error)

    logging.info("User viewed ticket list.")

def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip()
    if find_ticket_by_id(tickets, ticket_id):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(
            "Duplicate ticket ID entered: %s",
            ticket_id
        )
        return
    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Invalid price input while booking ticket"
            )

    seat_row = input("Nhập khu vực ghế: ").strip().upper()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            if seat_number <= 0:
                print("Số ghế phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number)
    }
    tickets.append(new_ticket)
    print(
        f"\nThành công: Đã đặt vé {ticket_id} "
        f"cho khách hàng {buyer_name}."
    )

    logging.info("Booked new ticket %s for %s", ticket_id,buyer_name)

def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    ticket = find_ticket_by_id(tickets, ticket_id)

    if not ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning("Change seat failed - Ticket %s not found", ticket_id)
        return
    new_row = input("Nhập khu vực ghế mới: ").strip().upper()

    while True:
        try:
            new_number = int(input("Nhập số ghế mới: "))
            if new_number <= 0:
                print("Số ghế phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    ticket["seat"] = (new_row, new_number)
    print(
        f"\nThành công: Đã đổi chỗ vé "
        f"{ticket_id} sang {new_row}-{new_number}."
    )
    logging.info("Seat changed for ticket %s to %s-%s",ticket_id,new_row,new_number)

def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()
    ticket = find_ticket_by_id(tickets, ticket_id)

    if not ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning( "Cancel ticket failed - Ticket %s not found", ticket_id)
        return

    if ticket["status"] == "Cancelled":
        print(
            f"\nVé {ticket_id} "
            f"đã ở trạng thái Cancelled trước đó."
        )
        return
    ticket["status"] = "Cancelled"
    print(f"\nThành công: Vé {ticket_id} đã được hủy.")

    logging.warning(
        "Ticket %s has been cancelled.",
        ticket_id
    )


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    try:
        booked_count = 0
        cancelled_count = 0
        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked_count += 1
            else:
                cancelled_count += 1
        total_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue}")
        logging.info("Revenue report generated. Total: %s",total_revenue)

    except KeyError as error:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")

        logging.error("Missing key while calculating revenue: %s", error )





if __name__ == "__main__":

    while True:
        choice = int(input("""=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
1. Xem danh sách vé đã bán
2. Đặt vé mới
3. Đổi chỗ ngồi (Cập nhật vé)
4. Hủy vé
5. Báo cáo doanh thu
6. Thoát chương trình
======================================== 
Chọn chức năng (1-6): """))

        match choice:
            case 1:
                display_tickets(ticket_db)
            case 2:
                book_ticket(ticket_db)
            case 3:
                change_seat(ticket_db)
            case 4:
                cancel_ticket(ticket_db)
            case 5:
                calculate_revenue(ticket_db)
            case 6:
                print("""Cảm ơn bạn đã sử dụng hệ thống 
                      quản lý vé Rikkei Esports.""")
                logging.info("Ticket management system closed.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

