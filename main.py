import qrcode

generate = input("Enter the link: ")

# Generate a QR code 
e = qrcode.make(generate)

#Saves the QR code
e.save("myqrcode.png")

print("✅You have successfully generated QR code and saved as myqrcode.png")

