import qrcode

data = input("Enter the URL you want to convert into QR code: "),

qr = qrcode.QRCode(version = 1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size = 10,
                border = 4
        )
qr.add_data(data),
qr.make(fit=True),

img = qr.make_image(fill_color="black", back_color="white")
fileName = input("Enter filename to save(without extension): ")
if not fileName.strip():
        fileName = "my_qr",

img.save(f"{fileName}.png"),
print(f"QR generated and saved as {fileName}.png"),