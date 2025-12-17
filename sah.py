import time
import requests
import random
from getpass import getpass
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json
import os

class FacebookShareBot:
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.config_file = 'fb_config.json'
        
    def get_user_credentials(self):
        """Get Facebook login credentials"""
        print("\n=== Facebook Share Bot ===\n")
        
        # Try to load saved credentials
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    use_saved = input(f"Use saved credentials for {config.get('email', '')}? (y/n): ").lower()
                    if use_saved == 'y':
                        return config['email'], config['password']
            except:
                pass
        
        # Get new credentials
        email = input("Enter Facebook email/phone: ")
        password = getpass("Enter Facebook password: ")
        
        # Ask to save
        save = input("Save credentials for next time? (y/n): ").lower()
        if save == 'y':
            with open(self.config_file, 'w') as f:
                json.dump({'email': email, 'password': password}, f)
        
        return email, password
    
    def setup_chrome_driver(self):
        """Setup Chrome driver with automatic installation"""
        print("[+] Setting up Chrome driver...")
        
        # Create Chrome options
        options = webdriver.ChromeOptions()
        
        # Basic options
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        # Anti-detection settings
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument('--disable-infobars')
        options.add_argument('--start-maximized')
        
        # Uncomment to run in background (headless)
        # options.add_argument('--headless')
        # options.add_argument('--no-sandbox')
        # options.add_argument('--disable-dev-shm-usage')
        
        try:
            # Automatically download and setup Chrome driver
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            
            # Execute CDP commands to bypass detection
            driver.execute_cdp_cmd('Network.setUserAgentOverride', {
                "userAgent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            })
            driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("[✓] Chrome driver setup complete!")
            return driver
            
        except Exception as e:
            print(f"[!] Error setting up Chrome driver: {e}")
            print("[!] Trying fallback method...")
            
            # Fallback to manual driver
            options.add_experimental_option("excludeSwitches", ["enable-logging"])
            return webdriver.Chrome(options=options)
    
    def selenium_method(self, post_url, share_count, delay):
        """Method 1: Using Selenium (Browser Automation)"""
        print("\n[+] Starting Selenium method...")
        
        email, password = self.get_user_credentials()
        
        # Setup Chrome browser with automatic driver installation
        driver = self.setup_chrome_driver()
        wait = WebDriverWait(driver, 15)
        
        try:
            # Login to Facebook
            print("[+] Logging in to Facebook...")
            driver.get("https://facebook.com")
            
            # Enter credentials
            email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
            pass_field = driver.find_element(By.ID, "pass")
            
            email_field.send_keys(email)
            pass_field.send_keys(password)
            pass_field.send_keys(Keys.RETURN)
            
            time.sleep(5)  # Wait for login
            
            # Check if login was successful
            if "login" in driver.current_url.lower():
                print("[!] Login may have failed. Please check credentials.")
                input("Press Enter to continue anyway...")
            
            # Start sharing
            print(f"[+] Starting {share_count} shares...")
            successful_shares = 0
            
            for i in range(1, share_count + 1):
                print(f"[{i}/{share_count}] Sharing post...")
                
                # Go to the post
                driver.get(post_url)
                time.sleep(3)
                
                try:
                    # Try to find and click share button
                    # Note: Facebook's HTML structure changes frequently
                    # You may need to update these selectors
                    
                    # Try multiple selectors for share button
                    share_selectors = [
                        "//span[contains(text(), 'Share')]",
                        "//div[@aria-label='Share']",
                        "//a[contains(@href, 'sharer.php')]",
                        "//div[contains(@role, 'button') and contains(@aria-label, 'Share')]",
                    ]
                    
                    share_button = None
                    for selector in share_selectors:
                        try:
                            share_button = driver.find_element(By.XPATH, selector)
                            if share_button.is_displayed():
                                share_button.click()
                                time.sleep(2)
                                break
                        except:
                            continue
                    
                    if share_button:
                        # Try to click "Share now" or "Share to News Feed"
                        share_now_selectors = [
                            "//span[contains(text(), 'Share now')]",
                            "//span[contains(text(), 'Share to News Feed')]",
                            "//div[@aria-label='Share to News Feed']",
                        ]
                        
                        for selector in share_now_selectors:
                            try:
                                share_now = driver.find_element(By.XPATH, selector)
                                share_now.click()
                                time.sleep(2)
                                print(f"    ✓ Share {i} completed")
                                successful_shares += 1
                                break
                            except:
                                continue
                        else:
                            print(f"    ⚠️ Could not find 'Share now' button")
                    else:
                        print(f"    ✗ Could not find Share button")
                        
                except Exception as e:
                    print(f"    ✗ Could not share: {str(e)[:50]}...")
                    print("    Tip: Facebook may have changed their interface")
                
                # Random delay to appear more human
                actual_delay = delay + random.randint(-2, 2)
                if i < share_count:  # Don't wait after last share
                    time.sleep(max(5, actual_delay))
            
            print(f"\n[✓] Completed {share_count} shares!")
            print(f"[+] Successful shares: {successful_shares}/{share_count}")
            
        except Exception as e:
            print(f"[!] Error during execution: {e}")
        finally:
            input("\nPress Enter to close browser...")
            driver.quit()
    
    def api_method(self, post_url, share_count, delay):
        """Method 2: Using Facebook API (Requires App Approval)"""
        print("\n[+] Starting API method...")
        print("[!] Note: This requires Facebook App approval")
        print("[!] You need to create an app at: developers.facebook.com")
        
        # Facebook API credentials
        app_id = input("Enter Facebook App ID: ")
        app_secret = input("Enter Facebook App Secret: ")
        access_token = input("Enter Access Token: ")
        
        # This is a basic template - you need proper Facebook API setup
        successful_shares = 0
        
        for i in range(1, share_count + 1):
            print(f"[{i}/{share_count}] Attempting API share...")
            
            # API endpoint for sharing
            # Actual endpoint depends on your app permissions
            api_url = f"https://graph.facebook.com/v18.0/me/feed"
            
            params = {
                'access_token': access_token,
                'link': post_url,
                'message': f"Shared via bot #{i}"
            }
            
            try:
                response = requests.post(api_url, params=params)
                if response.status_code == 200:
                    print(f"    ✓ Share {i} successful")
                    successful_shares += 1
                else:
                    print(f"    ✗ Failed: {response.json()}")
            except Exception as e:
                print(f"    ✗ Error: {e}")
            
            if i < share_count:
                time.sleep(delay)
        
        print(f"\n[✓] API sharing completed!")
        print(f"[+] Successful shares: {successful_shares}/{share_count}")
    
    def run(self):
        """Main bot runner"""
        print("=" * 50)
        print("FACEBOOK SHARE BOT WITH AUTO DRIVER INSTALLATION")
        print("=" * 50)
        
        # Get user inputs
        post_url = input("\nEnter Facebook post URL: ")
        share_count = int(input("How many shares? "))
        delay = int(input("Delay between shares (seconds, recommended 10+): "))
        
        # Validate inputs
        if share_count <= 0:
            print("[!] Share count must be positive!")
            return
        
        if delay < 5:
            print("[!] Warning: Delay less than 5 seconds may trigger Facebook detection!")
            proceed = input("Continue anyway? (y/n): ").lower()
            if proceed != 'y':
                return
        
        # Choose method
        print("\nChoose sharing method:")
        print("1. Browser Automation (Selenium) - Recommended")
        print("2. Facebook API - Requires App Setup")
        print("3. Simple Test Mode (No actual sharing)")
        
        choice = input("\nSelect method (1/2/3): ")
        
        if choice == "1":
            self.selenium_method(post_url, share_count, delay)
        elif choice == "2":
            self.api_method(post_url, share_count, delay)
        elif choice == "3":
            self.test_mode(post_url, share_count, delay)
        else:
            print("Invalid choice!")
    
    def test_mode(self, post_url, share_count, delay):
        """Test mode without actual sharing"""
        print("\n[+] TEST MODE - No actual sharing")
        print(f"[+] Would share: {post_url}")
        print(f"[+] {share_count} times with {delay} second delay")
        
        for i in range(1, share_count + 1):
            print(f"[{i}/{share_count}] Simulating share...")
            if i < share_count:
                time.sleep(delay)
        
        print(f"\n[✓] Test completed - {share_count} simulated shares")

if __name__ == "__main__":
    bot = FacebookShareBot()
    bot.run()