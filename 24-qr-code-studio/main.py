import argparse
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description='Generate a QR code PNG from text or a URL.')
    parser.add_argument('content',help='Text or URL to encode')
    parser.add_argument('-o','--output',default='qrcode.png',help='Output PNG path')
    parser.add_argument('--box-size',type=int,default=10)
    parser.add_argument('--border',type=int,default=4)
    args=parser.parse_args()
    if not 1<=args.box_size<=40 or not 1<=args.border<=20: parser.error('box-size must be 1..40 and border 1..20')
    try:
        import qrcode
        from qrcode.constants import ERROR_CORRECT_M
    except ImportError:
        parser.exit(2,'Missing dependency. Install it with: python -m pip install "qrcode[pil]"\n')
    qr=qrcode.QRCode(version=None,error_correction=ERROR_CORRECT_M,box_size=args.box_size,border=args.border)
    qr.add_data(args.content);qr.make(fit=True)
    image=qr.make_image(fill_color='black',back_color='white')
    output=Path(args.output);output.parent.mkdir(parents=True,exist_ok=True);image.save(output)
    print(f'Saved QR code to {output.resolve()}')

if __name__=='__main__': main()
