# Phishing Website Detection System

**Student:** Dnyaneshwari Bhoite  
**Class:** TYBSc Computer Science  
**Domain:** Cyber Security  
**Language:** Python  
**Framework:** Flask

## 1. Introduction
Phishing is a cybercrime technique in which a fraudulent website or message pretends to be trustworthy to trick people into sharing private information. This project demonstrates basic URL analysis to help users notice common warning signs.

## 2. Aim
To develop a simple web-based tool that checks a URL for common phishing indicators and displays an educational risk assessment.

## 3. Objectives
- Accept a website URL from the user.
- Check selected URL characteristics.
- Display observations and a risk category.
- Promote awareness about suspicious links.
- Demonstrate a basic Python and Flask application.

## 4. Modules
1. **User Interface:** Accepts a URL.
2. **URL Pre-processing:** Checks and normalizes the entered URL.
3. **Feature Checking:** Looks for selected warning signs such as missing HTTPS, IP-based hostnames, URL shorteners, excessive length, and suspicious words.
4. **Risk Assessment:** Calculates a simple heuristic score.
5. **Result Display:** Shows the verdict and reasons.

## 5. System Requirements
- Python 3.9 or newer
- Flask
- A web browser
- Windows, Linux, or macOS

## 6. Installation and Execution
1. Extract the project ZIP.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python app.py
   ```

5. Open the local address shown in the terminal (normally `http://127.0.0.1:5000`).
6. Enter a URL and select **Analyze URL**.

## 7. Working
The application receives a URL and checks it using simple rules. Each detected warning sign adds points to a score. The score is mapped to one of three labels: **No Major Warning Signs Found**, **Use Caution**, or **Potentially Suspicious**. The application does not open or contact the submitted website.

## 8. Limitations
- This is a rule-based educational prototype, not a trained machine-learning model.
- It does not use a live threat-intelligence database.
- It may produce false positives or false negatives.
- A low score does not prove a website is safe.
- HTTPS alone does not mean a website is trustworthy.

## 9. Future Scope
- Add a verified threat-intelligence API.
- Train and evaluate a machine-learning classifier using a properly licensed dataset.
- Add safe domain reputation checks.
- Improve multilingual cyber-safety guidance.
- Add test cases and evaluation metrics.

## 10. Conclusion
The project demonstrates how basic URL features can be used to explain phishing warning signs. It provides a simple awareness-focused interface and encourages users to verify website addresses before sharing sensitive information.

## Disclaimer
For education and awareness only. Do not use the result as the only basis for deciding whether a website is safe. Never enter passwords, OTPs, banking details, or other private information into suspicious websites.
