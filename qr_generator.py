import qrcode
import sys

def generate_qr_code(link, filename="qrcode.png"):
    """
    Generates a QR code from a given link and saves it as an image.
    """
    try:
        # Create QR code instance
        qr = qrcode.QRCode(
            version=1,  # Controls the size of the QR Code (1 is the smallest)
            error_correction=qrcode.constants.ERROR_CORRECT_L, # About 7% errors can be corrected
            box_size=10, # Size of each "box" or pixel in the QR code
            border=4,    # Border thickness (4 is default)
        )
        
        # Add the link/data to the QR code
        qr.add_data(link)
        qr.make(fit=True)
        
        # Create the image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save the image to a file
        img.save(filename)
        print(f"Success! QR code for '{link}' saved as '{filename}'")
        
    except Exception as e:
        print(f"An error occurred while generating the QR code: {e}")

if __name__ == "__main__":
    print("=== QR Code Generator ===")
    # Accept command line arguments if provided
    if len(sys.argv) > 1:
        link_to_encode = sys.argv[1]
    else:
        # Prompt the user if no argument is given
        link_to_encode = input("Please enter the link or text to generate a QR code for: ")
        
    # Generate the QR code
    generate_qr_code(link_to_encode)
