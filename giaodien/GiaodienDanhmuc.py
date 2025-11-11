import tkinter as tk
from tkinter import ttk, messagebox
from common.insertdanhmuc import insert_danhmuc
from common.delete_danhmuc import delete_danhmuc
from common.update_danhmuc import update_danhmuc
from common.get_danhmuc import get_all_danhmuc

def load_data():
    """Hiển thị toàn bộ danh mục"""
    for row in tree.get_children():
        tree.delete(row)

    danhmucs = get_all_danhmuc()
    if danhmucs:
        for dm in danhmucs:
            tree.insert("", tk.END, values=(dm["MaDM"], dm["TenDM"], dm["MoTa"]))

def add_danhmuc():
    """Thêm danh mục mới"""
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if ten == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    insert_danhmuc(ten, mota)
    messagebox.showinfo("Thành công", "Đã thêm danh mục mới!")
    clear_fields()
    load_data()

def delete_selected():
    """Xóa danh mục được chọn"""
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn 1 danh mục để xóa!")
        return

    values = tree.item(selected, "values")
    ma_dm = values[0]

    if messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa danh mục {ma_dm}?"):
        delete_danhmuc(ma_dm)
        load_data()
        clear_fields()

def update_selected():
    """Cập nhật danh mục"""
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục để sửa!")
        return

    values = tree.item(selected, "values")
    ma_dm = values[0]
    ten_moi = entry_ten.get().strip()
    mo_ta_moi = entry_mota.get().strip()

    if ten_moi == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    update_danhmuc(ma_dm, ten_moi, mo_ta_moi)
    messagebox.showinfo("Thành công", "Đã cập nhật danh mục!")
    load_data()
    clear_fields()

def on_tree_select(event):
    """Khi chọn 1 hàng trên bảng, hiển thị thông tin lên ô nhập"""
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    entry_ten.delete(0, tk.END)
    entry_ten.insert(0, values[1])
    entry_mota.delete(0, tk.END)
    entry_mota.insert(0, values[2])

def clear_fields():
    """Xóa trắng các ô nhập"""
    entry_ten.delete(0, tk.END)
    entry_mota.delete(0, tk.END)

# ==========================
# GIAO DIỆN TKINTER
# ==========================

root = tk.Tk()
root.title("Quản lý Danh Mục Sản Phẩm")
root.geometry("700x500")
root.resizable(False, False)

# ----- Nhãn & ô nhập -----
frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_ten = tk.Entry(frame_form, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Mô tả:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_mota = tk.Entry(frame_form, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# ----- Nút chức năng -----
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_add = tk.Button(frame_buttons, text="➕ Thêm", width=10, command=add_danhmuc, bg="#4CAF50", fg="white")
btn_add.grid(row=0, column=0, padx=5)

btn_update = tk.Button(frame_buttons, text="✏️ Sửa", width=10, command=update_selected, bg="#2196F3", fg="white")
btn_update.grid(row=0, column=1, padx=5)

btn_delete = tk.Button(frame_buttons, text="🗑️ Xóa", width=10, command=delete_selected, bg="#f44336", fg="white")
btn_delete.grid(row=0, column=2, padx=5)

btn_clear = tk.Button(frame_buttons, text="🔄 Làm mới", width=10, command=clear_fields, bg="#9C27B0", fg="white")
btn_clear.grid(row=0, column=3, padx=5)

# ----- Bảng hiển thị -----
columns = ("MaDM", "TenDM", "MoTa")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
tree.heading("MaDM", text="Mã DM")
tree.heading("TenDM", text="Tên danh mục")
tree.heading("MoTa", text="Mô tả")

tree.column("MaDM", width=80)
tree.column("TenDM", width=200)
tree.column("MoTa", width=350)

tree.pack(pady=10)
tree.bind("<<TreeviewSelect>>", on_tree_select)
# ----- Tải dữ liệu ban đầu -----
load_data()

root.mainloop()