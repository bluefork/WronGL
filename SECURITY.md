# Security Policy

## Reporting a Vulnerability

The security of WronGL is treated with the utmost seriousness. Any identified security vulnerability must not be reported through public GitHub issues. Instead, it should be reported via GitHub’s private vulnerability reporting feature or by contacting the maintainers directly.

Reports will be acknowledged within 72 hours, and an estimated timeline for remediation will be provided. Reporters are kindly requested to keep the vulnerability confidential until it has been addressed.

## Security Considerations & False Positives

### 1. Antivirus False Positives (Windows)
The standalone Windows executable (`WronGL.exe`) is built using `PyInstaller`. PyInstaller bundles the Python interpreter and required libraries into a single file. Due to the self-extracting nature of these executables, Windows Defender and some third-party antivirus software may flag the executable as a false positive (e.g., `Trojan:Script/Wacatac.B!ml`). 
**This is a known issue with PyInstaller.** The source code is fully open and available in this repository for auditing. If you encounter this, you can safely ignore the warning or whitelist the file.

### 2. Clipboard Monitoring
WronGL includes a "Smart Clipboard" feature that monitors the system clipboard to auto-paste copied text for conversion. 
- This data is processed **locally in your RAM**.
- No text, keystrokes, or clipboard data is ever sent to any external server or API.
- If you wish to disable this feature for privacy reasons, you can turn it off in the application settings.

### 3. Dependencies
We regularly monitor our dependencies (`pyperclip`, `pynput`, `wordfreq`, `customtkinter`) for known vulnerabilities. We use Dependabot to automatically alert us of any security advisories related to our supply chain.
