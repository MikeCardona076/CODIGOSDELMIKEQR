import qrcode
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data(input("Ingresa Texto:   "))
qr.make(fit=True)

img = qr.make_image(fill_color="orange", back_color="blue")
img.save(input("Ingresa el nombre de la imagen:   ") + ".png")