"""
QRcode.py

A simple qr code generator

Arguments:
    data: data to be encoded in the QR code (you would put a link here)
    output_path: path where generated image is created, includes the image name

Optional arguments:
    -e, --embedded_image: path to the image that would appear in the center of the QR code
    -m, --mask_image: path to the image that would turn into the QR code

Output: Png of a QR code

Note:
    For embedded and maks images make them square, recommended size 1000x1000px
"""
import argparse
from argparse import Namespace

import qrcode
from qrcode import constants
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import ImageColorMask

from pathlib import Path

from PIL import Image

def check_path(path: Path) -> None:
    """
    checks if path exists, if it doesn't, creates the parent directories

    Params:
        path (Path): path to generated image
    """
    parent_path = path.parent
    parent_path.mkdir(parents=True, exist_ok=True)

def generate_qrcode(args: Namespace) -> None:
    """
    generates a QR code image according to user arguments

    Params:
        args (Namespace): user arguments
    """

    qr = qrcode.QRCode(version=1,
                    error_correction=constants.ERROR_CORRECT_H)
    qr.add_data(args.data) 

    embedded_image = Image.open(args.embedded_image) if args.embedded_image is not None else None
    mask_image = Image.open(args.mask_image) if args.mask_image is not None else None
    
    color_mask = ImageColorMask(color_mask_image=mask_image) if mask_image is not None else None

    if color_mask:
        img = qr.make_image(image_factory=StyledPilImage, 
                            embedded_image=embedded_image, 
                            color_mask = color_mask)
    else:
        img = qr.make_image(image_factory=StyledPilImage, 
                            embedded_image=embedded_image)

    img.save(args.output_path)



if __name__=="__main__":
    """
    program entry point
    """
    parser = argparse.ArgumentParser(
                    prog='QRcode_AwA',
                    description='Generates qr codes for fweee ^w^')
    parser.add_argument('data')
    parser.add_argument('output_path')
    parser.add_argument('-e', '--embedded_image')
    parser.add_argument('-m', '--mask_image')

    args = parser.parse_args()
    
    check_path(Path(args.output_path))
    generate_qrcode(args)
    print("Generation successfull! :3")
    