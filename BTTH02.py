from functools import reduce
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
 ]

LINE = "="*60
LINEWITHMINUS = "-"*60

def check_the_list_is_empty(list):
    if(not list):
        return True
    return False

def split_the_word(str_value):
    return str_value.split("-")

def show_product_list(product_list):
    if(check_the_list_is_empty(product_list)):
        print("Danh sách trống !")
    else:
        print(
            f"{"-"*100} \n"
            f"{"DANH SÁCH TEM NHÃN".center(100, "=")}"
        )
        print(f"{"MÃ SP":<10} | {"TÊN SẢN PHẨM":<30} | {"GIÁ":<20} | {"RATING":<20} |")
        print("-"*100)
        for value in product_list:
            result = split_the_word(value)
            if(len(result) != 4):
                continue
            print(f"{result[0]:<10} | {result[1]:<30} | {(f"{int(result[2]):,}" + " VND"):<20} | {result[3] + "*":<20} |")
        print("-"*100)

def sort_list(product_list):
    result = sorted(product_list, key=lambda x: (-float(x.split("-")[3]), int(x.split("-")[2])))
    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công ! Cập nhật danh sách: ")
    for i, product in enumerate(result):
        print(f"{i+1}. {product}")
    
def total_product(product_list):
    total_list = []
    print("--- TỔNG GIÁ TRỊ KHO ---")
    for i in product_list:
        value = split_the_word(i)
        if(not value[2].isdigit()):
            continue
        total_list.append(int(value[2]))
    print(f"Tổng giá trị các mặt hàng hiện tại là: {reduce(lambda acc, cur: acc + cur,total_list,0):,} VND")
def show_menu():
    return int(input(
        f"{LINEWITHMINUS} \n"
        f"{" E-COMMERCE ANALYTICS ".center(60, "=")} \n"
        f"{"[1]. Hiển thị tem nhãn sản phẩm (format_map & F-String)".ljust(60, " ")} \n"
        f"{"[2]. Sắp xếp sản phẩm thông minh".ljust(60, " ")} \n"
        f"{"[3]. Tính tổng giá trị kho hàng (reduce)".ljust(60, " ")} \n"
        f"{"[4]. Đóng hệ thống".ljust(60, " ")} \n"
        f"{"".center(60, "=")} \n"
        f"{LINEWITHMINUS} \n"
        f">>> Nhập lựa chọn của bạn: "
        ))

def main():
    while True:
        try:
            choose = show_menu()
        except ValueError:
            print("Lựa chọn không phù hợp với dữ liệu !")
            continue 
        match choose:
            case 1:
                print()
                show_product_list(product_list=product_list)
                print()
            case 2:
                print()
                sort_list(product_list=product_list)
                print()
            case 3:
                print()
                total_product(product_list=product_list)
                print()
            case 4:
                print()
                print("Cảm ơn vì đã sử dụng chuong trình !")
                print()
                break 
            case _:
                print()
                print()
                
if __name__ == "__main__":
    main()
    
""" 
để trong hàm sort khi ta dùng tuple trong hàm xác định vid trong sorted 
và các tuple sẽ được so sánh thì trái sang phải trả về (-rating, price)
để có thể giải quyết được yêu cầu sắp xếp thì ta sẽ đảo dấu - để có thể sắp xếp đảo ngược

Hàm reduce có nhiệm vụ biến đổi một tập hợp thành một giá trị dúy nhất thông qua 
một hàm để sử lý

"""