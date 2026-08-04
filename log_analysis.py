import pandas as pd

def analyze_firewall_logs(csv_file):
    try:
        # 1. قراءة ملف البيانات
        df = pd.read_csv(csv_file)
        print("=== تم قراءة الملف بنجاح ===\n")
        
        # 2. استخراج رقم IP الذي استهلك أكبر قدر من البيانات
        max_data_row = df.loc[df['Data_Transferred'].idxmax()]
        top_ip = max_data_row['IP']
        max_bytes = max_data_row['Data_Transferred']
        print(f"1. الـ IP الذي استهلك أكبر قدر من البيانات: {top_ip} (بإجمالي: {max_bytes} bytes)")
        
        # 3. حساب المتوسط والانحراف المعياري لعدد محاولات تسجيل الدخول الخاطئة
        mean_failed = df['Failed_Logins'].mean()
        std_failed = df['Failed_Logins'].std()
        print(f"2. متوسط محاولات الدخول الخاطئة: {mean_failed:.2f}")
        print(f"   الانحراف المعياري لمحاولات الدخول الخاطئة: {std_failed:.2f}")
        
        # 4. استخراج جميع الأحداث المصنفة كـ 'Malware' وحفظها في ملف منفصل
        malware_df = df[df['Event'] == 'Malware']
        malware_df.to_csv('malware_events.csv', index=False)
        print(f"3. تم استخراج أحداث 'Malware' (عددها {len(malware_df)}) وحفظها في ملف 'malware_events.csv'")
        
    except FileNotFoundError:
        print(f"خطأ: الملف {csv_file} غير موجود!")
    except Exception as e:
        print(f"حدث خطأ أثناء معالجة البيانات: {e}")

if __name__ == "__main__":
    analyze_firewall_logs("firewall_logs.csv")
