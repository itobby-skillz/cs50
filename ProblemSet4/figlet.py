import sys
import random
import pyfiglet

args = sys.argv
args_count = len(args)
if (args_count != 1) and (args_count != 3):
    sys.exit(f"Invalid Args Count, {args_count}")

fg = pyfiglet.Figlet()
fonts = fg.getFonts()

if args_count == 1:
    random.shuffle(fonts)
    f = pyfiglet.figlet_format(input("Input: "), font=fonts[0])
    print(f)
else:
    font_arg = args[1]
    font = args[2]
    if font_arg != "-f" and font_arg != "--font":
        sys.exit("Invalid usage")
    if font not in fonts:
        sys.exit("Invalid usage")

    f = pyfiglet.figlet_format(input("Input: "), font=font)
    print(f)


