import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage

class CropDiseaseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Crop Disease Viewer")

        self.crop_list = ['Tomato', 'Hibiscus', 'Paddy', 'Maize', 'Chilli']

        # Create a combobox to select the crop
        self.crop_var = tk.StringVar()
        self.crop_var.set(self.crop_list[0])
        crop_combobox = ttk.Combobox(root, textvariable=self.crop_var, values=self.crop_list)
        crop_combobox.grid(row=0, column=0, padx=10, pady=10)

        # Button to view diseases
        view_button = tk.Button(root, text="View Diseases", command=self.show_diseases)
        view_button.grid(row=0, column=1, padx=10, pady=10)

        # Dictionary containing diseases for each crop and their image paths
        self.disease_info = {
            'Tomato': {
                'Late Blight': 'C:/Users/aravi/Yolo v8/train/images(tomato)/late blight 4.jpg',
                'Leaf Mold': r"C:\Users\aravi\Yolo v8\train\images(tomato)\Leaf Mold 2.jpeg",
                'Mosaic Virus': r"C:\Users\aravi\Yolo v8\train\images(tomato)\m6.jpeg",
                'Septoria Leaf': r"C:\Users\aravi\Yolo v8\train\images(tomato)\s3.jpeg",
                'Target Spot': r"C:\Users\aravi\Yolo v8\train\images(tomato)\t1.jpeg",
                'Yellow Leaf Curl': r"C:\Users\aravi\Yolo v8\train\images(tomato)\y1.jpeg"
            },
            'Hibiscus': {
                # Add hibiscus disease information here
            },
            # Add information for other crops as needed
        }

    def show_diseases(self):
        selected_crop = self.crop_var.get()

        # Create a new window for displaying diseases
        disease_window = tk.Toplevel(self.root)
        disease_window.title(f"Diseases of {selected_crop}")

        for disease, image_path in self.disease_info[selected_crop].items():
            # Load and display an image for each disease
            try:
                image = PhotoImage(file=image_path)
                label = tk.Label(disease_window, image=image, text=disease)
                label.image = image
                label.grid(padx=10, pady=10)

            except FileNotFoundError:
                tk.Label(disease_window, text=f"Image not found for {disease}").grid(padx=10, pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = CropDiseaseApp(root)
    root.mainloop()
