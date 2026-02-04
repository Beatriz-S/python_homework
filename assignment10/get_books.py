"""
Task 3: Extract Book Data from Durham County Library
Author: [Your Name]
Date: February 2026

This program uses Selenium to scrape book search results from
Durham County Library's website.
"""

# Task 3.1: Import required libraries
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import json
import time

# ============================================================================
# TASK 3.2: Load the web page
# ============================================================================
def load_search_page():
    """
    Load the Durham County Library search results page
    
    Returns:
        driver: Selenium WebDriver instance
    """
    # URL from Task 2
    url = "https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"
    
    # Set up Chrome driver with automatic driver management
    print("Setting up Chrome driver...")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    # Load the page
    print(f"Loading page: {url}")
    driver.get(url)
    
    # Wait for the page to load completely
    # Wait for search results to appear
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "cp-search-result-item"))
        )
        print("Page loaded successfully!")
    except Exception as e:
        print(f"Error waiting for page to load: {e}")
    
    # Give the page a moment to fully render
    time.sleep(2)
    
    return driver


# ============================================================================
# TASK 3.3: Find all li elements for search results
# ============================================================================
def find_search_results(driver):
    """
    Find all search result items on the page
    
    Args:
        driver: Selenium WebDriver instance
    
    Returns:
        list: List of WebElement objects for each search result
    """
    # Using the class value from Task 2: "cp-search-result-item"
    # Using tag name "li" to ensure we get the right elements
    print("\nFinding all search result <li> elements...")
    
    search_results = driver.find_elements(By.CSS_SELECTOR, "li.cp-search-result-item")
    
    print(f"Found {len(search_results)} search result items")
    
    return search_results


# ============================================================================
# TASK 3.5: Main loop - Extract data from each search result
# ============================================================================
def extract_book_data(search_results):
    """
    Extract title, author(s), and format-year from each search result
    
    Args:
        search_results: List of WebElement objects
    
    Returns:
        list: List of dictionaries containing book data
    """
    # Task 3.4: Create an empty list called results
    results = []
    
    print("\nExtracting data from each search result...\n")
    
    # Task 3.5: Iterate through the list of li entries
    for index, result in enumerate(search_results, 1):
        try:
            # Extract TITLE
            # From Task 2: Title is in <span class="title-content"> inside <h3 class="cp-title">
            print(f"Processing result #{index}...")
            
            title_element = result.find_element(By.CSS_SELECTOR, "span.title-content")
            title = title_element.text.strip()
            print(f"  Title: {title}")
            
            # Extract AUTHOR(S)
            # From Task 2: Author(s) are in <a class="author-link">
            # There can be multiple authors!
            author_elements = result.find_elements(By.CSS_SELECTOR, "a.author-link")
            
            if author_elements:
                # Get text from each author element and join with semicolon
                authors = [author.text.strip() for author in author_elements]
                author = "; ".join(authors)
                print(f"  Author(s): {author}")
            else:
                author = "Unknown"
                print(f"  Author(s): {author}")
            
            # Extract FORMAT and YEAR
            # From Task 2: Format-Year is in <span class="display-info-primary">
            # which is inside a div with class "cp-format-info"
            format_year_element = result.find_element(By.CSS_SELECTOR, "span.display-info-primary")
            format_year = format_year_element.text.strip()
            print(f"  Format-Year: {format_year}")
            
            # Create a dict with the three pieces of information
            book_dict = {
                "Title": title,
                "Author": author,
                "Format-Year": format_year
            }
            
            # Append the dict to results list
            results.append(book_dict)
            print(f"  ✓ Successfully extracted data for result #{index}\n")
            
        except Exception as e:
            print(f"  ✗ Error extracting data from result #{index}: {e}\n")
            continue
    
    print(f"Total books extracted: {len(results)}")
    
    return results


# ============================================================================
# TASK 3.6: Create DataFrame and print it
# ============================================================================
def create_dataframe(results):
    """
    Create a pandas DataFrame from the results list
    
    Args:
        results: List of dictionaries containing book data
    
    Returns:
        DataFrame: Pandas DataFrame with book data
    """
    print("\n" + "=" * 80)
    print("Creating DataFrame...")
    print("=" * 80 + "\n")
    
    # Create DataFrame from list of dicts
    df = pd.DataFrame(results)
    
    # Print the DataFrame
    print(df)
    
    return df


# ============================================================================
# OPTIONAL: Pagination - Get all results from all pages
# ============================================================================
def scrape_all_pages(driver, max_pages=None):
    """
    OPTIONAL: Scrape results from multiple pages
    
    Args:
        driver: Selenium WebDriver instance
        max_pages: Maximum number of pages to scrape (None = all pages)
    
    Returns:
        list: Combined list of all book data from all pages
    """
    all_results = []
    page_number = 1
    
    print("\n" + "=" * 80)
    print("SCRAPING MULTIPLE PAGES")
    print("=" * 80)
    
    while True:
        print(f"\n{'=' * 80}")
        print(f"SCRAPING PAGE {page_number}")
        print(f"{'=' * 80}")
        
        # Wait for results to load
        time.sleep(2)
        
        # Find search results on current page
        search_results = find_search_results(driver)
        
        if not search_results:
            print("No more results found. Stopping.")
            break
        
        # Extract data from current page
        page_results = extract_book_data(search_results)
        all_results.extend(page_results)
        
        print(f"\nTotal books collected so far: {len(all_results)}")
        
        # Check if we've reached max_pages limit
        if max_pages and page_number >= max_pages:
            print(f"\nReached maximum page limit ({max_pages}). Stopping.")
            break
        
        # Try to find the "Next" button
        try:
            # Look for the next page link
            # The next button has class "cp-pagination-item pagination__next-chevron"
            next_button = driver.find_element(
                By.CSS_SELECTOR, 
                "li.pagination__next-chevron:not(.pagination-item--disabled) a"
            )
            
            print(f"\n⏭️  Moving to page {page_number + 1}...")
            
            # Click the next button
            next_button.click()
            
            # IMPORTANT: Pause between pages to be respectful
            print("⏸️  Pausing 3 seconds between pages (respectful scraping)...")
            time.sleep(3)
            
            page_number += 1
            
        except Exception as e:
            print(f"\nNo more pages to scrape (reached the end or next button not found)")
            break
    
    print(f"\n{'=' * 80}")
    print(f"PAGINATION COMPLETE: Scraped {page_number} page(s)")
    print(f"Total books collected: {len(all_results)}")
    print(f"{'=' * 80}\n")
    
    return all_results


# ============================================================================
# MAIN FUNCTION
# ============================================================================
def main():
    """
    Main function to orchestrate the web scraping process
    """
    print("=" * 80)
    print("DURHAM COUNTY LIBRARY - BOOK DATA EXTRACTION")
    print("=" * 80)
    
    driver = None
    
    try:
        # Task 3.2: Load the web page
        driver = load_search_page()
        
        # Task 3.3: Find all li elements for search results
        search_results = find_search_results(driver)
        
        # Task 3.4 & 3.5: Create results list and extract data
        results = extract_book_data(search_results)
        
        # Task 3.6: Create DataFrame and print it
        df = create_dataframe(results)
        
        # ====================================================================
        # TASK 4: Write out the Data
        # ====================================================================
        
        # Task 4.1: Write the DataFrame to get_books.csv
        output_file = "get_books.csv"
        df.to_csv(output_file, index=False)
        print(f"\n✓ Task 4.1: DataFrame saved to: {output_file}")
        
        # Task 4.2: Write the results list to get_books.json
        json_file = "get_books.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"✓ Task 4.2: Results list saved to: {json_file}")
        
        # ====================================================================
        # OPTIONAL: Scrape multiple pages
        # ====================================================================
        # Uncomment the following lines to scrape multiple pages:
        
        # print("\n" + "=" * 80)
        # print("OPTIONAL: Would you like to scrape additional pages?")
        # print("=" * 80)
        # 
        # # Scrape up to 3 pages (or set to None for all pages)
        # all_results = scrape_all_pages(driver, max_pages=3)
        # 
        # # Create DataFrame with all results
        # df_all = pd.DataFrame(all_results)
        # print("\n" + "=" * 80)
        # print("COMBINED DATAFRAME FROM ALL PAGES")
        # print("=" * 80 + "\n")
        # print(df_all)
        # 
        # # Save combined results
        # df_all.to_csv("get_books_all_pages.csv", index=False)
        # print(f"\n✓ All results saved to: get_books_all_pages.csv")
        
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
    
    print("\n" + "=" * 80)
    print("SCRAPING COMPLETE")
    print("=" * 80)


# ============================================================================
# Run the program
# ============================================================================
if __name__ == "__main__":
    main()
