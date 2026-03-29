from PIL import Image

#open original image
img=Image.open("input.jpg")
pixels=img.load()

width,height=img.size

#---ENCRYPTION---

for i in range(min(width,height)):
  for j in range(i,min(width,height)):
    pixels[i,j],pixels[j,i]=pixels[j,i],pixels[i,j]

img.save("encrypted.jpg")
print("Encryption Done!")

#---DECRYPTION---

img=Image.open("encrypted.jpg")
pixels=img.load()

for i in range(min(width,height)):
  for j in range(i,min(width,height)):
    pixels[i,j],pixels[j,i]=pixels[j,i],pixels[i,j]

img.save("decrypted.jpg")
print("Decryption Done!")