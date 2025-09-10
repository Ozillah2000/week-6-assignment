import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def get_file_hash(content):
    """Generate a hash of the file content to detect duplicates."""
    return hashlib.md5(content).hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs separated by commas
    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Track previously downloaded file hashes to avoid duplicates
    downloaded_hashes = set()

    for url in [u.strip() for u in urls if u.strip()]:
        try:
            # Fetch the image with precautions
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()  # Raise exception for bad status codes

            # Check important headers before saving
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipping {url} (not an image, Content-Type={content_type})")
                continue

            # Read content
            content = response.content

            # Check for duplicates using hash
            file_hash = get_file_hash(content)
            if file_hash in downloaded_hashes:
                print(f"✗ Duplicate detected, skipping: {url}")
                continue
            downloaded_hashes.add(file_hash)

            # Get filename
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)

            # Save image
            with open(filepath, 'wb') as f:
                f.write(content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
