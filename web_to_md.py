import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md
import sys

def url_to_markdown(url, output_filename):
    """
    Fetches a URL and saves it as a Markdown file.
    """
    try:
        # 1. Fetch the webpage content
        print(f"Fetching {url}...")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Check for HTTP errors (e.g., 404)

        # 2. Parse the HTML
        soup = BeautifulSoup(response.content, 'html.parser')

        # 3. Clean up the HTML (Optional but recommended)
        # Remove script and style tags to avoid cluttering the markdown
        for script in soup(["script", "style", "meta", "noscript", "header", "footer"]):
            script.decompose()

        # You can select a specific element if you only want the main article
        # e.g., main_content = soup.find('main') or soup.find('article')
        # For now, we convert the body to ensure we capture everything.
        html_content = str(soup.body) if soup.body else str(soup)

        # 4. Convert to Markdown
        # heading_style="ATX" ensures we use # for headings instead of underlines
        markdown_text = md(html_content, heading_style="ATX")

        # 5. Save to file
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(markdown_text)
        
        print(f"Success! Saved to {output_filename}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Check if arguments were passed via command line
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
        output_file = "output.md"
        if len(sys.argv) > 2:
            output_file = sys.argv[2]
            
        url_to_markdown(target_url, output_file)
    else:
        # Interactive mode
        target_url = input("Enter the URL to convert: ")
        output_file = input("Enter the output filename (e.g., page.md): ")
        if not output_file:
            output_file = "output.md"
            
        url_to_markdown(target_url, output_file)