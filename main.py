import barcode
from barcode.writer import ImageWriter

data = input("Enter text/number for barcode: ")

code = barcode.get_barcode_class('code128')
barcode_img = code(data, writer=ImageWriter())
barcode_img.save("barcode_output")

print("Done!")