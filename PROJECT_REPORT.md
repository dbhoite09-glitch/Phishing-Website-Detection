# PROJECT REPORT
## Phishing Website Detection System

**Submitted by:** Dnyaneshwari Bhoite  
**Class:** TYBSc Computer Science  
**Subject Area:** Cyber Security

### 1. Preliminary Investigation
People often receive links through messages, emails, and social media. Some links may lead to imitation websites designed to collect personal information. Users may find it difficult to recognize suspicious URLs. This project explores a basic educational method for identifying selected URL warning signs.

### 2. Problem Statement
To create a simple application that accepts a website URL, checks common suspicious URL characteristics, and presents an understandable risk assessment to improve cyber-safety awareness.

### 3. Aim and Objectives
**Aim:** Develop a basic phishing website URL analysis tool using Python.

**Objectives:**
- Provide a simple interface for entering a URL.
- Inspect selected URL characteristics.
- Calculate a rule-based warning score.
- Display reasons behind the assessment.
- Educate users about phishing precautions.

### 4. Hardware and Software Requirements
**Hardware:** Computer, keyboard, display, internet connection for installing Flask if needed.

**Software:** Python 3.9+, Flask, HTML, CSS, and a modern web browser.

### 5. System Design
**Input:** Website URL entered by the user.

**Process:** URL normalization, hostname parsing, feature checks, score calculation.

**Output:** Risk category, score, and list of observations.

### 6. Implementation
The backend is written in Python using Flask. The `analyze_url()` function checks a small set of URL patterns. The frontend is written in HTML and CSS. The app does not visit the entered website.

### 7. Testing
Try the following sample inputs:
- `https://example.com`
- `http://192.0.2.10/login`
- `http://secure-account-verify.example.test`

These are demonstration examples only. The output is a heuristic assessment, not a factual verdict about a real website.

### 8. Advantages
- Easy to understand and use.
- Demonstrates Python web development.
- Explains why a URL may deserve caution.
- Does not transmit the submitted URL to an external service.

### 9. Limitations
The project uses a small set of manually selected rules. It is not a machine-learning model and cannot identify every phishing website. Results should not be treated as a guarantee.

### 10. Future Enhancements
A future version could use a trusted threat-intelligence service, a properly licensed dataset, machine-learning evaluation, and improved reporting.

### 11. Conclusion
The Phishing Website Detection System is a beginner-friendly cyber-security awareness project. It demonstrates URL parsing, rule-based analysis, and a web interface using Python and Flask.
