import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk
import os

from imgops import to_grayscale, to_binary
from histogram_ops import histogram_equalization
from interpolation import resize_nearest, resize_bilinear
from transforms import translate, scale, rotate, shear_x, shear_y
from filters import gaussian_filter, median_filter, sobel_filter


class UploadApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image Processing GUI")
        self.geometry("900x650")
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
        self.btn_upload.pack(side="left", padx=4)

        self.btn_gray = tk.Button(top_frame, text="Grayscale", command=self.convert_to_grayscale, state="disabled")
        self.btn_gray.pack(side="left", padx=4)

        self.btn_binary = tk.Button(top_frame, text="Binary", command=self.convert_to_binary, state="disabled")
        self.btn_binary.pack(side="left", padx=4)

        self.btn_hist_eq = tk.Button(top_frame, text="Histogram Eq", command=self.histogram_eq, state="disabled")
        self.btn_hist_eq.pack(side="left", padx=4)

        self.btn_resize = tk.Button(top_frame, text="Resize", command=self.resize_image, state="disabled")
        self.btn_resize.pack(side="left", padx=4)

        self.btn_transform = tk.Button(top_frame, text="Transform", command=self.transform_image, state="disabled")
        self.btn_transform.pack(side="left", padx=4)

        self.btn_filter = tk.Button(top_frame, text="Filter", command=self.apply_filter, state="disabled")
        self.btn_filter.pack(side="left", padx=4)

        self.btn_show_original = tk.Button(top_frame, text="Show Original", command=self.show_original, state="disabled")
        self.btn_show_original.pack(side="left", padx=4)

        # ===== Info label =====
        self.info_label = tk.Label(self, text="No image uploaded", bg="#222", fg="white", justify="left", anchor="w")
        self.info_label.pack(fill="x", padx=12)

        # ===== Image display =====
        self.img_label = tk.Label(self, bg="#111")
        self.img_label.pack(padx=12, pady=12, fill="both", expand=True)

    # --------------------------------------------------
    # Utility functions
    # --------------------------------------------------
    def display_image(self, img):
        disp = img.copy()
        disp.thumbnail((860, 480))
        self.tk_image = ImageTk.PhotoImage(disp)
        self.img_label.configure(image=self.tk_image)
        self.img_label.image = self.tk_image

    def update_info_basic(self, extra_text=""):
        if self.pil_image is None:
            return
        w, h = self.pil_image.size
        mode = self.pil_image.mode
        text = f"Image Path: {self.image_path}\nResolution: {w} x {h}\nMode: {mode}\n"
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
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff;*.webp")])
        if not path:
            return
        try:
            img = Image.open(path).convert("RGB")
            self.image_path = path
            self.original_image = img.copy()
            self.pil_image = img.copy()
            self.display_image(self.pil_image)
            self.update_info_basic()
            # Enable all processing buttons
            for btn in [self.btn_gray, self.btn_binary, self.btn_hist_eq, self.btn_resize,
                        self.btn_transform, self.btn_filter, self.btn_show_original]:
                btn.config(state="normal")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open image:\n{e}")

    def convert_to_grayscale(self):
        self.pil_image = to_grayscale(self.pil_image)
        self.display_image(self.pil_image)
        self.update_info_basic("Grayscale conversion applied\n")

    def convert_to_binary(self):
        bin_img, info_text = to_binary(self.pil_image)
        self.pil_image = bin_img
        self.display_image(bin_img)
        self.info_label.config(text=info_text)

    def histogram_eq(self):
        from histogram_ops import histogram_equalization
        gray_img = self.pil_image.convert("L")
        eq_img = histogram_equalization(gray_img)
        self.pil_image = eq_img.convert("RGB")
        self.display_image(self.pil_image)
        self.update_info_basic("Histogram equalization applied\n")

    def resize_image(self):
        nw = simpledialog.askinteger("Resize", "New width:", minvalue=1)
        nh = simpledialog.askinteger("Resize", "New height:", minvalue=1)
        if nw and nh:
            method = messagebox.askquestion("Resize Method", "Use Bilinear? (No = Nearest)")
            if method == "yes":
                self.pil_image = resize_bilinear(self.pil_image, nw, nh)
            else:
                self.pil_image = resize_nearest(self.pil_image, nw, nh)
            self.display_image(self.pil_image)
            self.update_info_basic(f"Resized to {nw}x{nh}\n")

    def transform_image(self):
        choice = simpledialog.askstring("Transform", "Choose: rotate, scale, translate, shear_x, shear_y")
        if not choice:
            return
        choice = choice.lower()
        img = self.pil_image
        if choice == "rotate":
            angle = simpledialog.askfloat("Rotate", "Angle (degrees):")
            if angle is not None:
                img = rotate(img, angle)
        elif choice == "scale":
            sx = simpledialog.askfloat("Scale", "Scale X:", minvalue=0.01)
            sy = simpledialog.askfloat("Scale", "Scale Y:", minvalue=0.01)
            if sx and sy:
                img = scale(img, sx, sy)
        elif choice == "translate":
            tx = simpledialog.askinteger("Translate", "Shift X:")
            ty = simpledialog.askinteger("Translate", "Shift Y:")
            if tx is not None and ty is not None:
                img = translate(img, tx, ty)
        elif choice == "shear_x":
            k = simpledialog.askfloat("Shear X", "Factor:")
            if k is not None:
                img = shear_x(img, k)
        elif choice == "shear_y":
            k = simpledialog.askfloat("Shear Y", "Factor:")
            if k is not None:
                img = shear_y(img, k)
        else:
            messagebox.showinfo("Invalid", "Unknown transform")
            return
        self.pil_image = img
        self.display_image(img)
        self.update_info_basic(f"Applied {choice} transform\n")

    def apply_filter(self):
        choice = simpledialog.askstring("Filter", "Choose: gaussian, median, sobel")
        if not choice:
            return
        choice = choice.lower()
        img = self.pil_image
        if choice == "gaussian":
            k = simpledialog.askinteger("Gaussian", "Kernel size (odd):", minvalue=1)
            sigma = simpledialog.askfloat("Gaussian", "Sigma:", minvalue=0.01)
            if k and sigma:
                img = gaussian_filter(img, k=k, sigma=sigma)
        elif choice == "median":
            k = simpledialog.askinteger("Median", "Kernel size (odd):", minvalue=1)
            if k:
                img = median_filter(img, k=k)
        elif choice == "sobel":
            img = sobel_filter(img)
        else:
            messagebox.showinfo("Invalid", "Unknown filter")
            return
        self.pil_image = img
        self.display_image(img)
        self.update_info_basic(f"Applied {choice} filter\n")

    def show_original(self):
        self.pil_image = self.original_image.copy()
        self.display_image(self.pil_image)
        self.update_info_basic("Showing original image\n")


if __name__ == "__main__":
    app = UploadApp()
    app.mainloop()
