# Import the hashlib library
# This library is used to generate cryptographic hash values such as SHA-256.
import hashlib


# Function to calculate the SHA-256 hash of a given file
# Parameter:
# file_path -> Path of the file whose hash needs to be generated
def calculate_hash(file_path):

    # Create a new SHA-256 hash object
    # This object will generate the unique fingerprint of the file.
    sha256 = hashlib.sha256()

    # Open the file in Binary Read mode ("rb")
    # Binary mode is used because files like images, PDFs, and documents
    # should be read as raw bytes instead of text.
    with open(file_path, "rb") as file:

        # Read the file in chunks of 4096 bytes (4 KB)
        # Reading in small chunks is memory-efficient,
        # especially for large files.
        while chunk := file.read(4096):

            # Add the current chunk to the hash calculation.
            # This continues until the entire file has been processed.
            sha256.update(chunk)

    # Return the final SHA-256 hash as a hexadecimal string.
    # This hash acts as the file's unique digital fingerprint.
    return sha256.hexdigest()