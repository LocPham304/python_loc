from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error


def delete_danhmuc(ma_dm):
    """Xóa danh mục theo MaDM"""
    conn = connect_mysql()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        sql = "DELETE FROM DanhMuc WHERE MaDM = %s"
        cursor.execute(sql, (ma_dm,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã xóa danh mục có MaDM = {ma_dm}")
        else:
            print(f"⚠️ Không tìm thấy danh mục có MaDM = {ma_dm}")

    except Error as e:
        print("❌ Lỗi khi xóa danh mục:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
