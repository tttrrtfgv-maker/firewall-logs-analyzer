import datetime

def log_events():
    now = datetime.datetime.now()
    timestamp = now.strftime("[%Y-%m-%d %H:%M:%S]")
    events = [
        "محاولة اختراق",
        "تغيير كلمة مرور",
        "حذف ملف حساس"
    ]
    with open("system_audit.txt", "a", encoding="utf-8") as file:
        for event in events:
            file.write(f"{timestamp} {event}\n")
    print("تم حفظ الأحداث بنجاح في الملف system_audit.txt")

if __name__ == "__main__":
    log_events()
