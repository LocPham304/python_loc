import mysql.connector
from mysql.connector import Error

def connect_mysql():
    """Hàm kết nối MySQL"""
    try:
        connection = mysql.connector.connect(
            host='localhost',       # địa chỉ máy chủ MySQL
            user='root',            # tên user (mặc định là root)
            password='',      # mật khẩu
            database=''  # tên database của bạn
        )

        if connection.is_connected():
            print("✅ Kết nối MySQL thành công!")
            return connection

    except Error as e:
        print("❌ Lỗi khi kết nối MySQL:", e)
        return None

# Gọi thử hàm
if __name__ == "__main__":
    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES;")
        for table in cursor.fetchall():
            print("📦", table[0])
        conn.close()
