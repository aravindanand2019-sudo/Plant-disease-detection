import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import subprocess
import os

class GradientCanvas(tk.Canvas):
    def __init__(self, master=None, **kwargs):
        tk.Canvas.__init__(self, master, **kwargs)
        self.bind("<Configure>", self.redraw_gradient)

    def create_gradient(self, color1, color2):
        self.color1 = color1
        self.color2 = color2
        self.redraw_gradient()
    def redraw_gradient(self, event=None):
        self.delete("gradient")
        width = self.winfo_width()
        height = self.winfo_height()
        for i in range(height):
            r = int(self.color1[0] + i * (self.color2[0] - self.color1[0]) / height)
            g = int(self.color1[1] + i * (self.color2[1] - self.color1[1]) / height)
            b = int(self.color1[2] + i * (self.color2[2] - self.color1[2]) / height)
            color = f'#{r:02x}{g:02x}{b:02x}'
            self.create_line(0, i, width, i, fill=color, tags="gradient")

class AuthenticationWindow:
    def __init__(self, master, callback):
        self.master = master
        self.callback = callback

        self.master.title("Authentication")
        gradient_canvas = GradientCanvas(master, width=400, height=400, highlightthickness=0)
        gradient_canvas.pack(fill=tk.BOTH, expand=True)
        gradient_canvas.create_gradient((0, 100, 0), (173, 216, 230))

        try:

            logo_image = Image.open(r"C:\Users\aravi\ML\logo.png")
            logo_image = logo_image.resize((380, 234), Image.BICUBIC)
            self.logo = ImageTk.PhotoImage(logo_image)
            self.logo_label = ttk.Label(gradient_canvas, image=self.logo, background="#00ff00")
            self.logo_label.grid(row=0, column=0, pady=10)
        except Exception as e:
            print(f"Error loading logo image: {e}")


        self.ignite_button = ttk.Button(
            gradient_canvas, text="Ignite", command=self.ignite,
            style='LightGreen.TButton'
        )
        self.ignite_button.grid(row=1, column=0, pady=10)

        # Define a custom style for the buttons
        self.style = ttk.Style()
        self.style.configure('LightGreen.TButton', foreground='black', background='#8FED8F')  # Light green color

        # Center the window on the screen
        self.center_window()

    def center_window(self):
        self.master.update_idletasks()
        width = self.master.winfo_width()
        height = self.master.winfo_height()
        x_offset = (self.master.winfo_screenwidth() - width) // 2
        y_offset = (self.master.winfo_screenheight() - height) // 2
        self.master.geometry(f"+{x_offset}+{y_offset}")

    def ignite(self):

        self.master.destroy()

        self.callback()

class CropDetectorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Crop Detector Application")


        self.master.configure(bg="#00ff00")

        try:

            creeper_left_image = Image.open(r"C:\Users\aravi\ML\7.gif")
            creeper_left_image = creeper_left_image.resize((279, 400), Image.BICUBIC)
            self.creeper_left = ImageTk.PhotoImage(creeper_left_image)
            self.creeper_left_label = ttk.Label(master, image=self.creeper_left, background="#00ff00")
            self.creeper_left_label.pack(side=tk.LEFT, padx=10)

            creeper_right_image = Image.open(r"C:\Users\aravi\ML\7.gif")
            creeper_right_image = creeper_right_image.resize((279, 400), Image.BICUBIC)
            self.creeper_right = ImageTk.PhotoImage(creeper_right_image)
            self.creeper_right_label = ttk.Label(master, image=self.creeper_right, background="#00ff00")
            self.creeper_right_label.pack(side=tk.RIGHT, padx=10)


            logo_image = Image.open(r"C:\Users\aravi\ML\logo.png")
            logo_image = logo_image.resize((380, 234), Image.BICUBIC)
            self.logo = ImageTk.PhotoImage(logo_image)
            self.logo_label = ttk.Label(master, image=self.logo, background="#00ff00")
            self.logo_label.pack(pady=10)
        except Exception as e:
            print(f"Error loading image: {e}")


        self.custom_font = ("Bodoni MT Black", 12)

        self.crop_label = ttk.Label(master, text="Select Crop:", font=self.custom_font, background="#00ff00")
        self.crop_label.pack(pady=10)

        self.crop_var = tk.StringVar()
        crops = ["Tomato", "Paddy", "Maize","Chilli"]
        self.crop_combobox = ttk.Combobox(master, textvariable=self.crop_var, values=crops, font=self.custom_font)
        self.crop_combobox.pack(pady=10)

        self.source_label = ttk.Label(master, text="Source Image:", font=self.custom_font, background="#00ff00")
        self.source_label.pack(pady=10)

        self.source_var = tk.StringVar()
        self.source_entry = ttk.Entry(master, textvariable=self.source_var, font=self.custom_font)
        self.source_entry.pack(pady=10)

        self.activate_button = ttk.Button(master, text="Detect", command=self.activate_environment, style='TButton', cursor='hand2')
        self.activate_button.pack(pady=20)

    def activate_environment(self):
        selected_crop = self.crop_var.get()
        source_image = self.source_var.get()

        if selected_crop and source_image:

            model_file = f"yolov8m_custom({selected_crop.lower()}).pt"


            batch_content = f"""
            @echo off
            call activate yolov8_custom
            cd C:\\Users\\aravi\\ML
            yolo task=detect mode=predict model={model_file} show=True conf=0.5 source="{source_image}"
            pause
            """


            batch_file_path = os.path.join(os.getcwd(), "run_yolo.bat")
            with open(batch_file_path, "w") as batch_file:
                batch_file.write(batch_content.strip())


            subprocess.Popen(['cmd.exe', '/K', batch_file_path])
'''def display_images_from_folder(folder_path):
    # Get list of all files in the folder
    files = os.listdir(folder_path)

    # Filter out non-image files
    image_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))]

    for image_file in image_files:
        # Construct the full path to the image
        image_path = os.path.join(folder_path, image_file)

        # Open and display the image
        with Image.open(image_path) as img:
            img.show()'''


folder_path = r'C:\Users\aravi\ML\runs\detect\predict'




def open_main_application():
    root = tk.Tk()


    root.geometry("")

    app = CropDetectorApp(root)
    root.mainloop()

auth_root = tk.Tk()
auth_app = AuthenticationWindow(auth_root, open_main_application)
auth_root.mainloop()



