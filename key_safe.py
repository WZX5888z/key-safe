import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import base64
import os
import sys


def get_app_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


class KeySafe:
    def __init__(self, root):
        self.root = root
        self.root.title("Key 保险箱 - 账号备忘录")
        self.root.geometry("640x520")

        self.data_file = os.path.join(get_app_dir(), "accounts_data.json")
        self.data = self.load_data()
        self.current_category = 0

        self.setup_ui()
        self.refresh_account_list()

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return self.get_default_data()
        return self.get_default_data()

    def get_default_data(self):
        return {
            "categories": [
                {"name": "工作", "password": "", "accounts": []},
                {"name": "个人", "password": "", "accounts": []},
                {"name": "测试", "password": "", "accounts": []}
            ]
        }

    def save_data(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def encode_password(self, password):
        return base64.b64encode(password.encode('utf-8')).decode('utf-8')

    def decode_password(self, encoded):
        if not encoded:
            return ""
        try:
            return base64.b64decode(encoded.encode('utf-8')).decode('utf-8')
        except Exception:
            return ""

    def setup_ui(self):
        search_frame = tk.Frame(self.root)
        search_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(search_frame, text="搜索:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.refresh_account_list())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=40)
        search_entry.pack(side=tk.LEFT, padx=5)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.notebook.bind('<<NotebookTabChanged>>', self.on_tab_changed)

        self.category_frames = []
        for i, category in enumerate(self.data["categories"]):
            frame = tk.Frame(self.notebook)
            self.notebook.add(frame, text=category["name"])
            self.category_frames.append(frame)
            self.setup_category_frame(frame, i)

    def setup_category_frame(self, frame, category_index):
        password_frame = tk.Frame(frame)
        password_frame.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(password_frame, text="当前分类密码:").pack(side=tk.LEFT)
        tk.Label(password_frame, text="********", fg="blue").pack(side=tk.LEFT, padx=5)

        tk.Button(password_frame, text="复制密码",
                  command=lambda: self.copy_password(category_index)).pack(side=tk.LEFT, padx=2)
        tk.Button(password_frame, text="设置密码",
                  command=lambda: self.set_password(category_index)).pack(side=tk.LEFT, padx=2)

        button_frame = tk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(button_frame, text="添加账号",
                  command=lambda: self.add_account(category_index)).pack(side=tk.LEFT)

        canvas = tk.Canvas(frame, highlightthickness=0)
        scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scrollbar.pack(side="right", fill="y")

        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        frame.account_list_frame = scrollable_frame

    def on_tab_changed(self, event):
        self.current_category = self.notebook.index(self.notebook.select())
        self.refresh_account_list()

    def refresh_account_list(self):
        frame = self.category_frames[self.current_category]
        list_frame = frame.account_list_frame

        for widget in list_frame.winfo_children():
            widget.destroy()

        search_text = self.search_var.get().lower()
        accounts = self.data["categories"][self.current_category]["accounts"]
        filtered_accounts = [acc for acc in accounts if search_text in acc.lower()]

        if not filtered_accounts:
            tk.Label(list_frame, text="（暂无账号，点击上方“添加账号”）", fg="gray").pack(pady=20)
            return

        for account in filtered_accounts:
            row = tk.Frame(list_frame)
            row.pack(fill=tk.X, pady=2, padx=2)

            tk.Label(row, text=account, width=40, anchor='w').pack(side=tk.LEFT)
            tk.Button(row, text="复制",
                      command=lambda acc=account: self.copy_account(acc)).pack(side=tk.LEFT, padx=2)
            tk.Button(row, text="删除",
                      command=lambda acc=account: self.delete_account(acc)).pack(side=tk.LEFT, padx=2)

    def copy_password(self, category_index):
        encoded_password = self.data["categories"][category_index]["password"]
        password = self.decode_password(encoded_password)
        if not password:
            messagebox.showwarning("提示", "该分类还未设置密码")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()
        messagebox.showinfo("成功", "密码已复制到剪贴板")

    def set_password(self, category_index):
        password = simpledialog.askstring("设置密码", "请输入密码:", show='*')
        if password is not None:
            self.data["categories"][category_index]["password"] = self.encode_password(password)
            self.save_data()
            messagebox.showinfo("成功", "密码已设置")

    def add_account(self, category_index):
        account = simpledialog.askstring("添加账号", "请输入账号:")
        if account:
            self.data["categories"][category_index]["accounts"].append(account)
            self.save_data()
            self.refresh_account_list()

    def copy_account(self, account):
        self.root.clipboard_clear()
        self.root.clipboard_append(account)
        self.root.update()
        messagebox.showinfo("成功", f"账号 {account} 已复制")

    def delete_account(self, account):
        if messagebox.askyesno("确认", f"确定要删除账号 {account} 吗?"):
            self.data["categories"][self.current_category]["accounts"].remove(account)
            self.save_data()
            self.refresh_account_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = KeySafe(root)
    root.mainloop()
