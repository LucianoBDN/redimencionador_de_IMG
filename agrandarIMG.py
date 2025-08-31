from PIL import Image

# Abrir imagen original
img = Image.open("imgs\logo.png")

# Redimensionar
img_resized = img.resize((2732, 2732))

# Guardar en nuevo archivo
img_resized.save("logo_2732.png")