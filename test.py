import qrcode

text = input("Ingresa Texto:   ")
nombre_img = input("Ingresa el nombre de la imagen:   ")

img = qrcode.make(text)
img = qrcode.make_image(fill_color="orange", back_color="blue")
img.save(nombre_img + ".png")