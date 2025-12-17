# Facebook Share Bot

A Python automation tool for sharing Facebook posts using Selenium browser automation. The bot includes automatic Chrome driver installation and anti-detection measures.

## ⚠️ Disclaimer

**This tool is for educational purposes only.** Use it responsibly and in accordance with:
- Facebook's Terms of Service
- Local laws and regulations
- Ethical considerations

Facebook may detect and restrict accounts using automation. Use at your own risk.

## Features

- **Auto Driver Installation**: Automatically downloads and configures ChromeDriver
- **Dual Sharing Methods**: Browser automation (Selenium) or Facebook API
- **Anti-Detection**: Bypasses basic bot detection mechanisms
- **Config Persistence**: Saves login credentials securely (optional)
- **Test Mode**: Simulates sharing without actual actions
- **Randomized Delays**: Mimics human behavior to avoid detection

## Prerequisites

- Python 3.7 or higher
- Google Chrome browser installed
- Facebook account

## Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

The bot can save your Facebook credentials in `fb_config.json` (excluded from Git). 
You can choose to save them during the first run or enter them manually each time.

**Note**: Credentials are stored locally in plain text. For security:
- Use a dedicated Facebook account
- Enable 2FA on your account
- Never share the config file

## Usage

Run the bot:
```bash
python sah.py
```

### Step-by-Step Process

1. **Enter Facebook post URL** - The post you want to share
2. **Specify share count** - How many times to share
3. **Set delay between shares** - Recommended: 10+ seconds to avoid detection
4. **Choose sharing method**:
   - **Method 1 (Recommended)**: Browser Automation using Selenium
   - **Method 2**: Facebook API (requires app setup)
   - **Method 3**: Test Mode (no actual sharing)

### Method 1: Selenium Browser Automation

- Opens Chrome browser automatically
- Logs into Facebook
- Navigates to the target post
- Clicks share buttons with multiple selector fallbacks
- Includes human-like delays and interactions

### Method 2: Facebook API

**Requirements**:
- Facebook Developer account
- Approved Facebook App with proper permissions
- App ID, App Secret, and Access Token

### Method 3: Test Mode

Simulates the sharing process without making any actual changes. Useful for:
- Testing the bot's flow
- Debugging
- Understanding how the bot works

## File Structure

```
├── sah.py              # Main bot script
├── requirements.txt    # Python dependencies
├── fb_config.json     # Credentials storage (gitignored)
└── README.md          # This file
```

## .gitignore

The following files are excluded from version control:
- `fb_config.json` - Contains sensitive credentials
- ChromeDriver binaries
- Python cache files

## Important Notes

### Facebook Detection
Facebook actively detects and blocks automation. To minimize risk:
- Use realistic delays (10-30 seconds minimum)
- Don't share excessively (keep under 50 shares/day)
- Consider using dedicated/test accounts
- Monitor for login checkpoints

### Selector Stability
Facebook frequently changes its HTML structure. If the bot stops working:
1. Check if selectors need updating
2. Inspect the new share button structure
3. Update the XPATH selectors in the code

### Legal & Ethical Use
- Only share content you have permission to share
- Respect Facebook's rate limits
- Don't use for spam, harassment, or malicious purposes
- Consider the impact on other users

## Troubleshooting

### ChromeDriver Issues
If automatic installation fails:
1. Ensure Chrome is updated to the latest version
2. Manually download ChromeDriver from: https://chromedriver.chromium.org/
3. Place it in your system PATH

### Login Problems
- Check your internet connection
- Verify Facebook credentials
- Disable 2FA temporarily for testing
- Try the "Continue anyway" option if login check fails

### Sharing Errors
- Facebook may have updated their interface
- The post might not be shareable (privacy settings)
- Your account may have temporary restrictions

## Limitations

- No guarantee against account restrictions
- Requires manual updates when Facebook changes UI
- API method needs Facebook app approval
- Limited by Facebook's anti-bot measures

## Contributing

Feel free to fork and improve the bot. Suggested improvements:
- Better error handling
- More robust selectors
- Proxy support
- Captcha solving integration
- Multi-account support

## License

Educational use only. Users are responsible for complying with all applicable laws and platform terms of service.

---

**Use responsibly and ethically.**