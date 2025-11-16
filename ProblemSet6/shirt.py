import sys

import PIL.ImageOps
from PIL import Image

args_count = len(sys.argv)
if args_count != 3:
    error = f"Too {'many' if args_count > 3 else 'few'} command line arguments!"
    sys.exit(error)

inputFile = sys.argv[1].strip()
outputFile = sys.argv[2].strip()
valid_extensions = (".png", ".jpg", "jpeg")
# if any(ext in url_string for ext in extensionsToCheck):
if not (inputFile.lower().endswith(valid_extensions) or outputFile.lower().endswith(valid_extensions)):
    sys.exit("Not a csv file!")

_, inputExtension = inputFile.split(".")
_, outputExtension = outputFile.split(".")
if inputExtension != outputExtension:
    sys.exit("Mismatched Extensions")
try:
    input_image = Image.open(inputFile)
    shirt_image = Image.open("shirt.png")
    size = shirt_image.size
    fitted_image = PIL.ImageOps.fit(input_image, size=size, method=Image.Resampling.BICUBIC, bleed=0.0, centering=(0.5, 0.5))

    fitted_image.paste(shirt_image, shirt_image)
    fitted_image.save(outputFile)

except FileNotFoundError:
    sys.exit("File not found!")
