from PIL import Image, ImageDraw, ImageFilter

S = 1024
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# corps du coffre
d.rounded_rectangle([0, 0, S-1, S-1], radius=int(S*0.16), fill=(20, 22, 26, 255))
# plaque
m = int(S*0.13)
d.rounded_rectangle([m, m, S-m, S-m], radius=int(S*0.06), fill=(34, 38, 44, 255))
d.rounded_rectangle([m, m, S-m, S-m], radius=int(S*0.06), outline=(58, 64, 72, 255), width=int(S*0.008))

# verrous en acier, deux par cote, traversant le bord de la plaque
bw, bh = int(S*0.115), int(S*0.032)
for y in (int(S*0.36), int(S*0.60)):
    d.rounded_rectangle([m-bw//2, y, m+bw//2, y+bh], radius=int(bh*0.3), fill=(150, 159, 169, 255))
    d.rounded_rectangle([S-m-bw//2, y, S-m+bw//2, y+bh], radius=int(bh*0.3), fill=(150, 159, 169, 255))

# la fente de lumiere au centre
glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
g = ImageDraw.Draw(glow)
w = int(S*0.022)
g.rectangle([S//2-w, int(S*0.20), S//2+w, int(S*0.80)], fill=(150, 195, 240, 255))
glow = glow.filter(ImageFilter.GaussianBlur(int(S*0.035)))
img = Image.alpha_composite(img, glow)

d = ImageDraw.Draw(img)
w = int(S*0.009)
d.rectangle([S//2-w, int(S*0.21), S//2+w, int(S*0.79)], fill=(232, 243, 255, 255))

sizes = [(256,256), (128,128), (64,64), (48,48), (32,32), (16,16)]
img.resize((256,256), Image.LANCZOS).save("coffre.ico", format="ICO", sizes=sizes)
print("ok")
