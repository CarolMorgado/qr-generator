import qrcode
data_qrcode = input('Enter text or URL: ').strip()
file_name = input('Enter file name: ').strip()
qr = qrcode.QRCode(box_size=10, border=5)
qr.add_data(data_qrcode)
image = qr.make_image(fill_color='black', back_color='white')
image.save(file_name+'.png')
