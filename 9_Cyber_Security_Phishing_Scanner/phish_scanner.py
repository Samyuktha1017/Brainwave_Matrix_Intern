
# Basic phishing link scanner: heuristics-based
import re, sys
suspicious_keywords = ['login', 'verify', 'update', 'secure', 'account']
def is_suspicious(url):
    url = url.lower()
    if any(k in url for k in suspicious_keywords): return True
    if re.search(r'@|//.*@', url): return True
    if re.search(r'\b\d{1,3}(?:\.\d{1,3}){3}\b', url): return True
    return False

if __name__ == '__main__':
    sample = sys.argv[1] if len(sys.argv)>1 else 'http://secure-login.example.com/verify'
    print(sample, "=>", "Suspicious" if is_suspicious(sample) else "Likely safe")
