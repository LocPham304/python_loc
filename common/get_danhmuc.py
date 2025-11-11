from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error

def get_all_danhmuc():
    """Lấy danh sách tất cả danh mục trong bảng DanhMuc"""
    conn = connect_mysql()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)  # Trả về dạng dict thay vì tuple
        sql = "SELECT MaDM, TenDM, MoTa FROM DanhMuc"
        cursor.execute(sql)
        danhmuc_list = cursor.fetchall()

        if danhmuc_list:
            print("📋 Danh sách danh mục:")
            for dm in danhmuc_list:
                print(f"- {dm['MaDM']}: {dm['TenDM']} ({dm['MoTa']})")
        else:
            print("⚠️ Chưa có danh mục nào trong bảng.")

        return danhmuc_list

    except Error as e:
        print("❌ Lỗi khi lấy danh sách danh mục:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
