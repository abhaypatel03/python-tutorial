import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO

root = tk.Tk()
root.geometry("700x700")

image_urls = [
"https://images.unsplash.com/photo-1771736813330-46491cbd9736?w=600",
"https://images.unsplash.com/photo-1773240306707-2a07fc569fde?w=600",
"https://images.unsplash.com/photo-1773182124784-63f642db8937?w=600"
]

final_images = []

for url in image_urls:
    try:
        response = requests.get(url)
        img = Image.open(BytesIO(response.content))
        img = img.resize((600,600))
        photo = ImageTk.PhotoImage(img)
        final_images.append(photo)
    except:
        print("Image load nahi hui:", url)

label = tk.Label(root)
label.pack()

index = 0

def show():
    global index
    label.config(image=final_images[index])
    index = (index+1) % len(final_images)
    root.after(2000, show)

show()
root.mainloop()