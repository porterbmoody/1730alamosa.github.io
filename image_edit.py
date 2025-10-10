from PIL import Image

image_path = 'media/pic4.jpg'
img = Image.open(image_path)
rotated_img = img.rotate(180, expand=True)
rotated_img.save('media/pic_.jpg')
print(f"Image '{image_path}' rotated and saved as 'rotated_example.jpg'")

