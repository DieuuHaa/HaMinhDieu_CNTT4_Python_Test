class Product :
    def __init__(self, id, name, price, quantity_sold , discount):
        self.id = id 
        self.name= name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount =discount
        self.total_revenue= 0.0
        self.revenue_type ='' 
        
    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount
        return self.total_revenue
    
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = 'Thấp'
        elif self.total_revenue < 20000000:
            self.revenue_type ="Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type ='Khá'
        else :
            self.revenue_type ="Cao"
        
    
class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        # Nhập mã sản phẩm
        while True:
            id = input("Mã sản phẩm: ").strip().upper()

            if not id :
                print("Mã sản phẩm không được rỗng!")
            elif any(p.id == id for p in self.products):
                print("Mã sản phẩm đã tồn tại") 
            else:
                break

        # Nhập tên sản phẩm
        while True:
            name = input("Tên sản phẩm: ").strip()

            if not name:
                print("Tên sản phẩm không được rỗng!")
            else:
                break
  
        # Nhập giá bán
        while True:
            try:
                price = float(input("Giá bán sản phẩm: "))

                if price < 0:
                    print("Giá bán phải lớn hơn hoặc bằng 0!")
                else:
                    break

            except ValueError:
                print("Giá bán phải là số!")
        
        # Nhập số lượng đã bán
        while True:
            try:
                quantity_sold = int(input("Số lượng sản phẩm đã bán: "))

                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng phải từ 0 đến 10,000!")
                else:
                    break

            except ValueError:
                print("Số lượng phải là số nguyên!")
                
                
        # Nhập giảm giá
        while True:
            try:
                discount = float(input("Nhập số tiền giảm giá cho sản phẩm: "))

                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0!")
                else:
                    break

            except ValueError:
                print("Giảm giá phải là số!")
        
        new_product = Product(id, name,float(price),int(quantity_sold), float(discount))
        new_product.calculate_revenue()
        new_product.classify_revenue()
        self.products.append(new_product)
   
        
    def show_all(self,products=None):
        print("--- DANH SÁCH SẢN PHẨM ---")
        if products is None:
            products =self.products
            
        if not products:
            print("--- Hiện không có sản phẩm trong kho ---")
            return
        print(f"{"Mã SP":<7} | {'Tên SP':<15} | {"Gía":<10} | {'Số lượng đã bán':<155} | {'Giam giá':<10} | {"Tổng doanh thu":<15}| {'Đánh giá'}")
        for p in products:
            print(f"{p.id:<7} | {p.name :<15} | {p.price :<10} | {p.quantity_sold :<15} | {p.discount :<10} | {p.total_revenue :<15}| {p.revenue_type}")
        
    def update_product(self):
        update_id = input("Nhập id sản phẩm cần sửa: ").strip().upper()
        found_id = None
        for p in self.products:
            if p.id == update_id:
                found_id = p
                break
        if found_id is None:
            print("Không tìm thấy sản phẩm!")
            return        
         # Nhập giá bán
        while True:
            try:
                price = float(input("Giá bán sản phẩm: "))

                if price < 0:
                    print("Giá bán phải lớn hơn hoặc bằng 0!")
                else:
                    break

            except ValueError:
                print("Giá bán phải là số!")
        
        # Nhập số lượng đã bán
        while True:
            try:
                quantity_sold = int(input("Số lượng sản phẩm đã bán: "))

                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng phải từ 0 đến 10,000!")
                else:
                    break

            except ValueError:
                print("Số lượng phải là số nguyên!")
                 
        # Nhập giảm giá
        while True:
            try:
                discount = float(input("Nhập số tiền giảm giá cho sản phẩm: "))

                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0!")
                else:
                    break

            except ValueError:
                print("Giảm giá phải là số!")

        found_id.price = price
        found_id.quantity_sold = quantity_sold
        found_id.discount = discount
        found_id.calculate_revenue()
        found_id.classify_revenue()
        print("Cập nhập thông tin thành công!")
    
    def delete_product(self):
        delete_id = input("Nhập id sản phẩm cần sửa: ").strip().upper()
        found_id = None
        for p in self.products:
            if p.id == delete_id:
                found_id = p
                break
        if found_id is None:
            print("Không tìm thấy sản phẩm!")
            return        
        while True:
            choice = input(" Bạn có chắc muốn xóa sản phẩm này không? (Y/N) : ").strip().lower()
            if choice =='y':
                self.products.remove(found_id)
                print("Xóa sản phẩm thành công!")
                break
            elif choice == 'n':
                print("Hủy thao tác xóa!")
                return     
            else:
                print("Lựa chọn không hợp lệ!!!")
                continue
            
    def search_product(self):
        search_name = input("Nhập tên sản phẩm cần tìm: ").strip().lower()
        found_product =[]
        for p in self.products:
            if search_name in p.name.lower():
                found_product.append(p)
        if not found_product:
            print(f"Không tìm thấy sản phẩm có tên {search_name}")
            return
        
        self.show_all(found_product)
        
    
    def statistics(self):
        revenue_stat = {
            "Thấp": 0,
            "Trung bình": 0,
            "Khá": 0,
            "Cao": 0
        }

        for p in self.products:
            revenue_stat[p.revenue_type] += 1

        print("--- THỐNG KÊ DOANH THU ---")
        print(f"{'Phân loại doanh thu':<20} | {'Số lượng sản phẩm':<20}")

        for key, value in revenue_stat.items():
            print(f"{key:<20} | {value:<20}")
            
        
        
main = ProductManager()
while True:
    choice = input('''
        ================ MENU ================
        1. Hiển thị danh sách sản phẩm
        2. Thêm sản phẩm mới
        3. Cập nhật sản phẩm
        4. Xóa sản phẩm
        5. Tìm kiếm sản phẩm
        6. Thống kê doanh thu
        7. Thoát
        =====================================
        Nhập lựa chọn của bạn:  ''').strip()
    match choice:
        case '1':
            main.show_all()
        case '2':
            main.add_product()
        case '3':
            main.update_product()
        case '4':
            main.delete_product()
        case '5':
            main.search_product()
        case '6':
            main. statistics()
        case '7':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        case _:
            print("Lựa chọn không hợp lệ!!!")
       
        










