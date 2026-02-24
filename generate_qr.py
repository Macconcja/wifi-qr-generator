import qrcode
from qrcode.image.styledpil import StyledPilImage

SSID = "CarlinosNet"
PASSWORD = "LaReteCheMeritiamo.94.97"
SECURITY = "WPA"

wifi_string = f"WIFI:T:{SECURITY};S:{SSID};P:{PASSWORD};;"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(wifi_string)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("wifi_qrcode.png")

print("QR code generato: wifi_qrcode.png")
print(f"Rete: {SSID}")
