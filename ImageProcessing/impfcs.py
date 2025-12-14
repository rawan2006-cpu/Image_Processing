import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

from imgops import to_grayscale, to_binary


class UploadApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image Processing GUI")
        self.geometry("800x560")
        self.configure(bg="#222")

        # ===== Image state =====
        self.image_path = None
        self.original_image = None
        self.pil_image = None
        self.tk_image = None

        # ===== Top buttons frame =====
        top_frame = tk.Frame(self, bg="#222")
        top_frame.pack(fill="x", padx=12, pady=8)

        self.btn_upload = tk.Button(top_frame, text="Upload Image", command=self.upload_image)
        self.btn_upload.pack(side="left", padx=(0, 8))

        self.btn_gray = tk.Button(
            top_frame,
            text="Convert to Grayscale",
            command=self.convert_to_grayscale,
            state="disabled",
        )
        self.btn_gray.pack(side="left", padx=(0, 8))

        self.btn_binary = tk.Button(
            top_frame,
            text="Convert to Binary",
            command=self.convert_to_binary,
            state="disabled",
        )
        self.btn_binary.pack(side="left", padx=(0, 8))

        self.btn_show_original = tk.Button(
            top_frame,
            text="Show Original",
            command=self.show_original,
            state="disabled",
        )
        self.btn_show_original.pack(side="left")

        # ===== Info label =====
        self.info_label = tk.Label(
            self,
            text="No image uploaded",
            bg="#222",
            fg="white",
            justify="left",
            anchor="w",
        )
        self.info_label.pack(fill="x", padx=12)

        # ===== Image display =====
        self.img_label = tk.Label(self, bg="#111")
        self.img_label.pack(padx=12, pady=12, fill="both", expand=True)

    # --------------------------------------------------
    # Utility functions
    # --------------------------------------------------
    def display_image(self, img):
        disp = img.copy()
        disp.thumbnail((760, 420))
        self.tk_image = ImageTk.PhotoImage(disp)
        self.img_label.configure(image=self.tk_image)
        self.img_label.image = self.tk_image

    def update_info_basic(self, extra_text=""):
        if self.pil_image is None:
            return
        w, h = self.pil_image.size
        mode = self.pil_image.mode
        text = (
            f"Image Path: {self.image_path}\n"
            f"Resolution: {w} x {h}\n"
            f"Mode: {mode}\n"
        )
        try:
            size_kb = round(os.path.getsize(self.image_path) / 1024, 2)
            text += f"File Size: {size_kb} KB\n"
        except Exception:
            pass
        text += extra_text
        self.info_label.config(text=text)

    # --------------------------------------------------
    # Actions
    # --------------------------------------------------
    def upload_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff;*.webp")]
        )
        if not path:
            return
        try:
            img = Image.open(path).convert("RGB")
            self.image_path = path
            self.original_image = img.copy()
            self.pil_image = img.copy()

            self.display_image(self.pil_image)
            self.update_info_basic()

            self.btn_gray.config(state="normal")
            self.btn_binary.config(state="normal")
            self.btn_show_original.config(state="normal")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open image:\n{e}")

    def convert_to_grayscale(self):
        if self.pil_image is None:
            messagebox.showinfo("No image", "Please upload an image first.")
            return

        gray = to_grayscale(self.pil_image)
        self.pil_image = gray
        self.display_image(gray)

        self.update_info_basic(extra_text="Grayscale conversion applied\n")

    def convert_to_binary(self):
        if self.pil_image is None:
            messagebox.showinfo("No image", "Please upload an image first.")
            return

        bin_img, info_text = to_binary(self.pil_image)
        self.pil_image = bin_img
        self.display_image(bin_img)

        self.info_label.config(text=info_text)

    def show_original(self):
        if self.original_image is None:
            return
        self.pil_image = self.original_image.copy()
        self.display_image(self.pil_image)
        self.update_info_basic()


if __name__ == "__main__":
    app = UploadApp()
    app.mainloop()
