from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error

def update_danhmuc(ma_dm, ten_moi=None, mo_ta_moi=None):
    """Cập nhật thông tin danh mục theo MaDM"""
    conn = connect_mysql()
    if conn is None:
        return

    try:
        cursor = conn.cursor()

        # Kiểm tra xem có gì cần cập nhật không
        if ten_moi is None and mo_ta_moi is None:
            print("⚠️ Không có dữ liệu để cập nhật.")
            return

        # Xây dựng câu lệnh SQL động
        sql = "UPDATE DanhMuc SET "
        values = []

        if ten_moi is not None:
            sql += "TenDM = %s"
            values.append(ten_moi)
        if mo_ta_moi is not None:
            if len(values) > 0:
                sql += ", "
            sql += "MoTa = %s"
            values.append(mo_ta_moi)

        sql += " WHERE MaDM = %s"
        values.append(ma_dm)

        cursor.execute(sql, tuple(values))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã cập nhật danh mục có MaDM = {ma_dm}")
        else:
            print(f"⚠️ Không tìm thấy danh mục có MaDM = {ma_dm}")

    except Error as e:
        print("❌ Lỗi khi cập nhật danh mục:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
