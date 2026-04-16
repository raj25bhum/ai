import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from predict import predict_image
print("App started");

def upload_image():
    file_path = filedialog.askopenfilename()
    
    if file_path:
        img = Image.open(file_path)
        img = img.resize((250, 250))
        img_tk = ImageTk.PhotoImage(img)

        panel.config(image=img_tk)
        panel.image = img_tk

        result = predict_image(file_path)
        label.config(text="Prediction: " + result)

# Create window
root = tk.Tk()
root.title("Crop Disease Detection")
root.geometry("400x450")

title = tk.Label(root, text="Crop Disease Prediction", font=("Arial", 16))
title.pack(pady=10)

btn = tk.Button(root, text="Upload Leaf Image", command=upload_image)
btn.pack(pady=10)

panel = tk.Label(root)
panel.pack()

label = tk.Label(root, text="", font=("Arial", 14))
label.pack(pady=20)

# VERY IMPORTANT (this was likely missing)
root.mainloop()