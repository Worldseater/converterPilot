import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from tkinterdnd2 import TkinterDnD, DND_FILES

class WebPConverter(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("Конвертер в WebP (с DnD)")
        self.geometry("500x300")
        
        # Область для перетаскивания
        self.drop_label = tk.Label(
            self,
            text="Перетащите файлы сюда",
            relief="groove",
            padx=50,
            pady=50
        )
        self.drop_label.pack(pady=20)
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind('<<Drop>>', self.handle_drop)
        
        # Остальной интерфейс (качество, кнопки)
        tk.Label(self, text="Качество (1-100):").pack()
        self.quality_var = tk.IntVar(value=80)
        tk.Entry(self, textvariable=self.quality_var, width=10).pack()
        
        tk.Button(
            self,
            text="Выбрать файлы",
            command=self.select_files
        ).pack(pady=10)
        
        tk.Button(
            self,
            text="Открыть папку с результатами",
            command=self.open_output_folder
        ).pack(pady=10)
        
        self.output_dir = os.path.join(os.getcwd(), "converted_webp")
        os.makedirs(self.output_dir, exist_ok=True)
    
    def handle_drop(self, event):
        files = self.tk.splitlist(event.data)
        self.convert_files(files)
    
    def select_files(self):
        files = filedialog.askopenfilenames(
            title="Выберите изображения",
            filetypes=[("Изображения", "*.jpg *.jpeg *.png")]
        )
        if files:
            self.convert_files(files)
    
    def convert_files(self, files):
        quality = self.quality_var.get()
        success = 0
        
        for file_path in files:
            try:
                img = Image.open(file_path).convert("RGB")
                filename = os.path.basename(file_path)
                output_path = os.path.join(self.output_dir, f"{os.path.splitext(filename)[0]}.webp")
                img.save(output_path, 'webp', quality=quality)
                success += 1
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка с {os.path.basename(file_path)}: {e}")
        
        messagebox.showinfo("Готово!", f"Успешно конвертировано: {success}/{len(files)}")
    
    def open_output_folder(self):
        if os.path.exists(self.output_dir):
            os.startfile(self.output_dir)
        else:
            messagebox.showwarning("Ошибка", "Папка не найдена. Сначала конвертируйте файлы.")

if __name__ == "__main__":
    app = WebPConverter()
    app.mainloop()

    