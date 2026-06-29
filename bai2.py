from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    lis_order = []
    for i in orders:
        if status == i["status"]:
            lis_order.append(i)

    return lis_order

"""
Endpoint hiện tại có Path Parameter không?
-> có vì "/orders/status/{status}"

Path Parameter trong bài này là gì?
-> {status}"
Khi gọi /orders/status/pending, biến status nhận giá trị gì? 
nhận giá trị là pending 

Vì sao API hiện tại trả về sai dữ liệu?
vì trong hàm trên luôn trả về toàn bộ orders chứ chưa có status được lọc 

Dòng code nào đang khiến API bỏ qua giá trị status?
-> return orders
"""