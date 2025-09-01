from database import Database

def run_app():
    db = Database("pharmacy.db")
    while True:
        print("\n--- نظام تسيير مخزون الصيدلية ---")
        print("1. إضافة دواء")
        print("2. عرض كل الأدوية")
        print("3. تحديث كمية دواء")
        print("4. حذف دواء")
        print("5. خروج")
        choice = input("اختر عملية: ")
        if choice == "1":
            name = input("اسم الدواء: ")
            qty = int(input("الكمية: "))
            db.add_medicine(name, qty)
        elif choice == "2":
            for med in db.get_all_medicines():
                print(med)
        elif choice == "3":
            name = input("اسم الدواء: ")
            qty = int(input("الكمية الجديدة: "))
            db.update_medicine(name, qty)
        elif choice == "4":
            name = input("اسم الدواء: ")
            db.delete_medicine(name)
        elif choice == "5":
            break
        else:
            print("خيار غير صحيح")