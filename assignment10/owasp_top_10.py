"""
Task 6: Scraping Structured Data - OWASP Top 10 Security Risks
Author: [Your Name]
Date: February 2026

This script extracts the OWASP Top 10 security vulnerabilities
from the OWASP website using Selenium and XPath.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import csv
import time

# ============================================================================
# TASK 6.1 & 6.2: Set up and load the OWASP page
# ============================================================================
def load_owasp_page():
    """
    Load the OWASP Top 10 page using Selenium
    
    Returns:
        driver: Selenium WebDriver instance
    """
    # URL to scrape
    url = "https://owasp.org/www-project-top-ten/"
    
    print("=" * 80)
    print("OWASP TOP 10 SECURITY RISKS - WEB SCRAPING")
    print("=" * 80)
    print(f"\nLoading page: {url}")
    
    # Set up Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    # Load the page
    driver.get(url)
    
    # Wait for the page to load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        print("✓ Page loaded successfully!\n")
    except Exception as e:
        print(f"Error loading page: {e}")
    
    # Give page extra time to render
    time.sleep(2)
    
    return driver


# ============================================================================
# TASK 6.3: Find each of the top 10 vulnerabilities using XPath
# ============================================================================
def extract_top_10_vulnerabilities(driver):
    """
    Extract the OWASP Top 10 vulnerabilities with titles and links
    
    Args:
        driver: Selenium WebDriver instance
    
    Returns:
        list: List of dictionaries containing vulnerability data
    """
    print("-" * 80)
    print("EXTRACTING TOP 10 VULNERABILITIES")
    print("-" * 80)
    
    vulnerabilities = []
    
    # The OWASP Top 10 vulnerabilities are typically in a list structure
    # They're usually in <a> tags with specific patterns
    # Let's try multiple XPath strategies
    
    try:
        # Strategy 1: Find links that contain "A01", "A02", etc. (OWASP naming convention)
        # These are typically the vulnerability links
        xpath_patterns = [
            # Try finding links with specific OWASP naming patterns
            "//a[contains(@href, '/Top10/A') or contains(text(), 'A0')]",
            # Alternative: Find all links in main content
            "//main//a[contains(@href, 'OWASP_Top_Ten')]",
            # Another pattern: Links in article or div containers
            "//article//a[contains(text(), 'A0')]",
            "//div[@class='container']//a[contains(text(), 'A0')]"
        ]
        
        found_vulnerabilities = []
        
        # Try each XPath pattern
        for xpath in xpath_patterns:
            try:
                elements = driver.find_elements(By.XPATH, xpath)
                if elements and len(elements) >= 10:
                    found_vulnerabilities = elements
                    print(f"✓ Found {len(elements)} elements using XPath pattern")
                    break
            except:
                continue
        
        # If we didn't find with specific patterns, try a more general approach
        if not found_vulnerabilities:
            # Look for all links and filter for Top 10 patterns
            all_links = driver.find_elements(By.TAG_NAME, "a")
            found_vulnerabilities = [
                link for link in all_links 
                if link.text and ('A0' in link.text or 'A1' in link.text)
            ]
        
        print(f"Found {len(found_vulnerabilities)} potential vulnerability links\n")
        
        # Extract data from each vulnerability link
        count = 0
        for element in found_vulnerabilities:
            try:
                # Get the title text
                title = element.text.strip()
                
                # Get the href link
                href = element.get_attribute('href')
                
                # Skip if empty or not a valid vulnerability entry
                if not title or not href:
                    continue
                
                # Filter to only include actual Top 10 entries (A01-A10)
                # Check if title contains A0X or A10 pattern
                if not any(f'A{i:02d}' in title or f'A{i}' in title for i in range(1, 11)):
                    continue
                
                # Create dict for this vulnerability
                vuln_dict = {
                    'title': title,
                    'href': href
                }
                
                vulnerabilities.append(vuln_dict)
                count += 1
                
                print(f"[{count:2d}] {title}")
                print(f"     Link: {href}\n")
                
                # Stop after we have 10
                if count >= 10:
                    break
                    
            except Exception as e:
                print(f"Error extracting element: {e}")
                continue
        
        print(f"Successfully extracted {len(vulnerabilities)} vulnerabilities")
        
    except Exception as e:
        print(f"Error during extraction: {e}")
        import traceback
        traceback.print_exc()
    
    return vulnerabilities


# ============================================================================
# TASK 6.4: Print the list and write to CSV
# ============================================================================
def print_vulnerabilities(vulnerabilities):
    """
    Print the vulnerabilities list
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
    """
    print("\n" + "=" * 80)
    print("EXTRACTED VULNERABILITIES LIST")
    print("=" * 80 + "\n")
    
    for i, vuln in enumerate(vulnerabilities, 1):
        print(f"{i}. {vuln['title']}")
        print(f"   {vuln['href']}\n")


def save_to_csv(vulnerabilities, filename="owasp_top_10.csv"):
    """
    Save vulnerabilities to CSV file
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
        filename: Output CSV filename
    """
    print("-" * 80)
    print(f"SAVING TO CSV: {filename}")
    print("-" * 80)
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['title', 'href']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data rows
            for vuln in vulnerabilities:
                writer.writerow(vuln)
        
        print(f"✓ Successfully saved {len(vulnerabilities)} vulnerabilities to {filename}")
        
    except Exception as e:
        print(f"Error saving to CSV: {e}")


# ============================================================================
# MAIN FUNCTION
# ============================================================================
def main():
    """
    Main function to orchestrate the OWASP Top 10 scraping
    """
    driver = None
    
    try:
        # Task 6.2: Load the OWASP page
        driver = load_owasp_page()
        
        # Task 6.3: Extract the top 10 vulnerabilities using XPath
        vulnerabilities = extract_top_10_vulnerabilities(driver)
        
        if vulnerabilities:
            # Task 6.4: Print the list
            print_vulnerabilities(vulnerabilities)
            
            # Task 6.4: Save to CSV
            save_to_csv(vulnerabilities)
            
            print("\n" + "=" * 80)
            print("SCRAPING COMPLETE!")
            print("=" * 80)
            print(f"Total vulnerabilities extracted: {len(vulnerabilities)}")
            print(f"Output file: owasp_top_10.csv")
        else:
            print("\n⚠ Warning: No vulnerabilities were extracted.")
            print("The page structure may have changed or XPath needs adjustment.")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Close the browser
        if driver:
            print("\nClosing browser...")
            driver.quit()
            print("✓ Browser closed")


# ============================================================================
# Run the program
# ============================================================================
if __name__ == "__main__":
    main()
