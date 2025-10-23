import os
from PIL import Image
import pillow_avif
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

def select_input():
    folder = filedialog.askdirectory(title="选择AVIF文件夹")
    if folder:
        input_path_var.set(folder)

def select_output():
    folder = filedialog.askdirectory(title="选择输出文件夹")
    if folder:
        output_path_var.set(folder)

def convert_images():
    input_folder = input_path_var.get()
    output_folder = output_path_var.get()

    if not input_folder or not output_folder:
        messagebox.showwarning("提示", "请先选择输入和输出文件夹！")
        return

    os.makedirs(output_folder, exist_ok=True)

    count = 0
    failed = 0
    log_text.delete(1.0, tk.END)
    log_text.insert(tk.END, f"开始批量转换：{input_folder} → {output_folder}\n")

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".avif"):
            input_path = os.path.join(input_folder, filename)
            output_name = os.path.splitext(filename)[0] + ".jpg"
            output_path = os.path.join(output_folder, output_name)

            try:
                with Image.open(input_path) as img:
                    img.convert("RGB").save(output_path, "JPEG", quality=95)
                count += 1
                log_text.insert(tk.END, f"✅ 成功：{filename}\n")
            except Exception as e:
                failed += 1
                log_text.insert(tk.END, f"❌ 失败：{filename} ({e})\n")

    log_text.insert(tk.END, f"\n转换完成！成功 {count} 个，失败 {failed} 个。\n")
    messagebox.showinfo("完成", f"转换完成！成功 {count} 个，失败 {failed} 个。")

# ----------------------------
# 主界面布局（使用 grid）
# ----------------------------
root = tk.Tk()
root.title("AVIF → JPG 批量转换器")
root.geometry("640x420")
root.resizable(False, False)

# 路径变量
input_path_var = tk.StringVar()
output_path_var = tk.StringVar()

# 输入文件夹
tk.Label(root, text="输入文件夹：").grid(row=0, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=input_path_var, width=55).grid(row=0, column=1, padx=5, pady=10)
tk.Button(root, text="浏览", command=select_input, width=8).grid(row=0, column=2, padx=5, pady=10)

# 输出文件夹
tk.Label(root, text="输出文件夹：").grid(row=1, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=output_path_var, width=55).grid(row=1, column=1, padx=5, pady=10)
tk.Button(root, text="浏览", command=select_output, width=8).grid(row=1, column=2, padx=5, pady=10)

# 开始按钮
tk.Button(root, text="开始转换", command=convert_images, bg="#4CAF50", fg="white", width=15, height=2).grid(row=2, column=0, columnspan=3, pady=10)

# 日志输出框
log_text = scrolledtext.ScrolledText(root, width=75, height=14)
log_text.grid(row=3, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()
