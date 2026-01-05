# Create animated gif with python back and forward
# pillow.readtheddocs.io for PIL
# Terminal: 
# python 5-costumes.py costume1.gif costume2.gif

import sys

from PIL import Image

# Open and empty list called images 
# to accumulates all the images
images = []

# Use a loop to Iterate all the elements of the list 
# and add them
# sys.argv[1:] is a list starts with the location 1
for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

    
images[0].save(
    "costumes.gif", save_all=True, append_images=[images[1]], duration=200, loop=0
)