import time
import requests
import random
from getpass import getpass
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
    
    def selenium_method(self, post_url, share_count, delay):
        """Method 1: Using Selenium (Browser Automation)"""
        print("\n[+] Starting Selenium method...")
        
        email, password = self.get_user_credentials()
        
        # Setup Chrome browser
        options = webdriver.ChromeOptions()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        # Uncomment to run in background (headless)
        # options.add_argument('--headless')
        
        driver = webdriver.Chrome(options=options)
        wait = WebDriverWait(driver, 10)
        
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
            
            time.sleep(3)  # Wait for login
            
            # Start sharing
            print(f"[+] Starting {share_count} shares...")
            
            for i in range(1, share_count + 1):
                print(f"[{i}/{share_count}] Sharing post...")
                
                # Go to the post
                driver.get(post_url)
                time.sleep(2)
                
                try:
                    # Try to find and click share button
                    # Note: Facebook's HTML structure changes frequently
                    # You may need to update these selectors
                    
                    # Wait for page to load
                    time.sleep(2)
                    
                    # Method 1: Click share button
                    share_button = wait.until(
                        EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Share')]"))
                    )
                    share_button.click()
                    
                    time.sleep(1)
                    
                    # Click "Share now" or "Share to News Feed"
                    share_now = wait.until(
                        EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Share now') or contains(text(), 'Share to News Feed')]"))
                    )
                    share_now.click()
                    
                    print(f"    ✓ Share {i} completed")
                    
                except Exception as e:
                    print(f"    ✗ Could not share: {str(e)[:50]}...")
                    print("    Tip: Facebook may have changed their interface")
                
                # Random delay to appear more human
                actual_delay = delay + random.randint(-2, 2)
                if i < share_count:  # Don't wait after last share
                    time.sleep(max(1, actual_delay))
            
            print(f"\n[✓] Completed {share_count} shares!")
            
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
                else:
                    print(f"    ✗ Failed: {response.json()}")
            except Exception as e:
                print(f"    ✗ Error: {e}")
            
            time.sleep(delay)
    
    def run(self):
        """Main bot runner"""
        print("=" * 50)
        print("FACEBOOK SHARE BOT")
        print("=" * 50)
        
        # Get user inputs
        post_url = input("\nEnter Facebook post URL: ")
        share_count = int(input("How many shares? "))
        delay = int(input("Delay between shares (seconds, recommended 10+): "))
        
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
            time.sleep(delay)
        
        print(f"\n[✓] Test completed - {share_count} simulated shares")

if __name__ == "__main__":
    bot = FacebookShareBot()
    bot.run()