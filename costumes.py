import sys

from PIL import Image

def main():
    if len(sys.argv) < 2:
        sys.exit("uaage:python costumes.py image1 image2..")

    images = []
    for arg in sys.argv[1:]:
        try:
            image = Image.open(arg)
            images.append(image)
        except Expection:
            sys.exit(f"cannot open image: {arg}")
    images[0].save(
        "costumes.gif",
         save_all=True,
        append_images=images[1:],
         duration=200,
          loop=0
    )

if __name__=="__main__":
    main()   
  