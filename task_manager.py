import sys

# قائمة لتخزين المهام
tasks = []

def show_menu():
    print("\n--- 📝 مدير المهام الذكي ---")
    print("1. عرض المهام")
    print("2. إضافة مهمة جديدة")
    print("3. حذف مهمة")
    print("4. خروج")

def main():
    while True:
        show_menu()
        choice = input("\nاختر رقماً (1-4): ")

        if choice == '1':
            if not tasks:
                print("\n⚠️ لا توجد مهام حالياً.")
            else:
                print("\n--- قائمة مهامك ---")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == '2':
            new_task = input("اكتب المهمة الجديدة: ")
            tasks.append(new_task)
            print("✅ تم إضافة المهمة بنجاح.")

        elif choice == '3':
            if not tasks:
                print("\n⚠️ القائمة فارغة، لا يوجد ما تحذفه.")
            else:
                try:
                    task_num = int(input("أدخل رقم المهمة المراد حذفها: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"🗑️ تم حذف: {removed}")
                    else:
                        print("❌ رقم غير صحيح.")
                except ValueError:
                    print("❌ يرجى إدخال رقم فقط.")

        elif choice == '4':
            print("👋 مع السلامة! بالتوفيق في تعلم البرمجة.")
            break
        else:
            print("❌ اختيار خاطئ، حاول مرة أخرى.")

if __name__ == "__main__":
    main()


