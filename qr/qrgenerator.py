import qrcode

url=input("Enter the URL:").strip() #to srip any unnecessary whitespace
file_path= "C:\\Users\\Sagar\\OneDrive\\Desktop\\qrcode.png"

#we need to create an object 
qr=qrcode.QRCode() #QRCode is a constructor of the qrcode module
qr.add_data(url)

img=qr.make_image() #this will generate the qr image
img.save(file_path) #to save the image

print("QR code is generated")