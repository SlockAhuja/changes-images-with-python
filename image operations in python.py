# Ahuja Slock
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
img = Image.open(r'C:\Users\student\Desktop\MU.jpg')
img.show()

#create a new image
new_img=Image.new("RGB",(200,200),color="white")
new_img.show()
new_img=Image.new("L",(200,200),color="white")
new_img.show()


#resize image

from PIL import Image
img = Image.open(r'C:\Users\student\Desktop\MU.jpg')
#resize to 100*100 pixels
resized_img = img.resize((100,100))
resized_img.show()

from PIL import Image
img = Image.open(r'C:\Users\student\Desktop\MU.jpg')
#resize to 100*100 pixels
resized_img = img.resize((800,400))
resized_img.show()


#arithmetic operations(Add,Subtract)
from PIL import Image ,ImageChops
img1 = Image.open(r'C:\Users\student\Desktop\MU.jpg').resize((300,300))
img2 = Image.open(r'C:\Users\student\Desktop\MU.jpg').resize((300,300))


added = ImageChops.add(img1 , img2)
added.show()

substracted = ImageChops.substract(img1 , img2)
substracted.show()

#convert image to grayscale


img = Image.open(r'C:\Users\student\Desktop\MU.jpg')
gray = img.convert("L")#L = mode = #grayscale
gray.show()


red,green,blue = img.split()
zeroed_band = red.point(lambda _:0)
red_merge = Image.merge("RGB",(red,zeroed_band,zeroed_band))
green_merge = Image.merge("RGB",(zeroed_band,green,zeroed_band))
blue_merge = Image.merge("RGB",(zeroed_band,zeroed_band,blue))
red_merge.show()
green_merge.show()
blue_merge.show()
