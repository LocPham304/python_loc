from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error


def insert_danhmuc(ten_dm, mo_ta=None):
    """Thêm mới một danh mục vào bảng DanhMuc"""
    conn = connect_mysql()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        sql = "INSERT INTO DanhMuc (TenDM, MoTa) VALUES (%s, %s)"
        values = (ten_dm, mo_ta)
        cursor.execute(sql, values)
        conn.commit()
        print(f"✅ Đã thêm danh mục: {ten_dm}")

    except Error as e:
        print("❌ Lỗi khi thêm danh mục:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()