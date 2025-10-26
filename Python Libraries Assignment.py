import requests
import os
from urllib.parse import urlparse
from pathlib import Path

class ImageDownloader:
    def __init__(self, download_dir="downloaded_images"):
        self.download_dir = download_dir
        self.create_download_directory()
    
    def create_download_directory(self):
        """Create download directory if it doesn't exist"""
        try:
            os.makedirs(self.download_dir, exist_ok=True)
            print(f"✅ Download directory ready: {self.download_dir}")
        except Exception as e:
            print(f"❌ Error creating directory: {e}")
    
    def extract_filename(self, url, content_type=None):
        """Extract filename from URL or generate one"""
        try:
            # Try to get filename from URL path
            parsed_url = urlparse(url)
            path = parsed_url.path
            if path and '.' in path:
                filename = os.path.basename(path)
                if filename.strip():
                    return filename
            
            # Generate filename based on content type or default
            if content_type and 'image' in content_type:
                extension = content_type.split('/')[-1]
                return f"image_{hash(url) % 10000}.{extension}"
            else:
                return f"downloaded_image_{hash(url) % 10000}.jpg"
                
        except Exception as e:
            print(f"⚠️  Error extracting filename, using default: {e}")
            return f"image_{hash(url) % 10000}.jpg"
    
    def download_image(self, url):
        """
        Download image from URL with comprehensive error handling
        
        Args:
            url (str): The image URL to download
            
        Returns:
            str: Path to downloaded file or None if failed
        """
        print(f"\n🌐 Attempting to download: {url}")
        
        try:
            # 1. Send HTTP request with timeout and headers
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(
                url, 
                headers=headers, 
                timeout=10,  # 10 second timeout
                stream=True  # Stream for large files
            )
            
            # 2. Check for HTTP errors
            response.raise_for_status()
            
            # 3. Verify content type is an image
            content_type = response.headers.get('content-type', '')
            if not content_type.startswith('image/'):
                print(f"❌ URL does not point to an image. Content-Type: {content_type}")
                return None
            
            # 4. Extract or generate filename
            filename = self.extract_filename(url, content_type)
            filepath = os.path.join(self.download_dir, filename)
            
            # 5. Save image in binary mode
            with open(filepath, 'wb') as file:
                for chunk in response.iter_content(chunk_size=8192):
                    file.write(chunk)
            
            # 6. Verify file was created and has content
            file_size = os.path.getsize(filepath)
            if file_size == 0:
                os.remove(filepath)
                print("❌ Downloaded file is empty")
                return None
            
            print(f"✅ Successfully downloaded: {filename} ({file_size} bytes)")
            return filepath
            
        except requests.exceptions.Timeout:
            print("❌ Request timed out. The server took too long to respond.")
        except requests.exceptions.ConnectionError:
            print("❌ Connection error. Check your internet connection or the URL.")
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP Error: {e.response.status_code} - {e.response.reason}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")
        except IOError as e:
            print(f"❌ File system error: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
        
        return None
    
    def download_multiple_images(self, urls):
        """Download multiple images with progress reporting"""
        successful_downloads = []
        
        print(f"\n📥 Starting batch download of {len(urls)} images...")
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] Processing...")
            result = self.download_image(url)
            if result:
                successful_downloads.append(result)
        
        print(f"\n📊 Download Summary:")
        print(f"   ✅ Successful: {len(successful_downloads)}")
        print(f"   ❌ Failed: {len(urls) - len(successful_downloads)}")
        print(f"   📁 Location: {os.path.abspath(self.download_dir)}")
        
        return successful_downloads

def main():
    """Main function with example usage"""
    print("=" * 60)
    print("🖼️  IMAGE DOWNLOADER TOOL")
    print("=" * 60)
    
    # Initialize downloader
    downloader = ImageDownloader()
    
    # Example image URLs (replace with actual URLs you want to test)
    example_urls = [
        "https://picsum.photos/200/300",  # Random image
        "https://httpbin.org/image/jpeg",  # Test image
        "https://invalid-url-that-does-not-exist.com/image.jpg",  # Will fail
        "https://picsum.photos/400/300",  # Another random image
    ]
    
    while True:
        print("\n🎯 OPTIONS:")
        print("1. Download example images")
        print("2. Enter custom image URL")
        print("3. Enter multiple URLs")
        print("4. Exit")
        
        choice = input("\nChoose option (1-4): ").strip()
        
        if choice == '1':
            print("\n📥 Downloading example images...")
            downloader.download_multiple_images(example_urls)
            
        elif choice == '2':
            url = input("Enter image URL: ").strip()
            if url:
                downloader.download_image(url)
            else:
                print("❌ Please enter a valid URL")
                
        elif choice == '3':
            print("Enter image URLs (one per line). Type 'done' when finished:")
            urls = []
            while True:
                url = input().strip()
                if url.lower() == 'done':
                    break
                if url:
                    urls.append(url)
            if urls:
                downloader.download_multiple_images(urls)
            else:
                print("❌ No URLs entered")
                
        elif choice == '4':
            print("👋 Thank you for using Image Downloader!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-4.")

# Ubuntu Principles Implementation
def demonstrate_ubuntu_principles():
    """
    Demonstrate how the program implements Ubuntu principles
    """
    print("\n" + "=" * 50)
    print("🌍 UBUINTU PRINCIPLES IMPLEMENTATION")
    print("=" * 50)
    
    principles = {
        "1. Community": """
        🤝 CONNECTS TO WIDER WEB COMMUNITY:
        • Fetches images from various online sources
        • Uses proper User-Agent headers to identify respectfully
        • Can download from any public image URL
        """,
        
        "2. Respect": """
        🙏 GRACEFUL ERROR HANDLING:
        • Handles connection timeouts without crashing
        • Manages HTTP errors (404, 500, etc.) gracefully
        • Validates content types before downloading
        • Provides clear, user-friendly error messages
        """,
        
        "3. Sharing": """
        📂 ORGANIZES FOR LATER SHARING:
        • Creates dedicated download directory
        • Uses meaningful filenames from URLs
        • Keeps all downloaded images in one organized location
        • Easy to find and share downloaded content
        """,
        
        "4. Practicality": """
        🛠️ SERVES REAL NEEDS:
        • Solves common problem of image downloading
        • Batch download capability for efficiency
        • File verification to ensure quality
        • Easy-to-use interactive interface
        """
    }
    
    for principle, description in principles.items():
        print(f"\n{principle}")
        print(description)

if __name__ == "__main__":
    # Show Ubuntu principles
    demonstrate_ubuntu_principles()
    
    # Run the main program
    main()