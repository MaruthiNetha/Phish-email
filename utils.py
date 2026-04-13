import re
from urllib.parse import urlparse

def extract_features(email_text):
    features = {}
    
    # 1. Find all URLs
    urls = re.findall(r'(https?://[^\s]+)', email_text)
    features['url_count'] = len(urls)
    
    # 2. Check for IP addresses in URLs
    ip_pattern = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
    features['has_ip_link'] = 1 if re.search(ip_pattern, email_text) else 0
    
    # 3. Check for "Urgency" words manually
    urgency_words = ['urgent', 'suspended', 'unauthorized', 'action required', 'minutes left']
    found_urgency = any(word in email_text.lower() for word in urgency_words)
    features['urgency_detected'] = 1 if found_urgency else 0
    
    # 4. Check for the "@" symbol in a URL (common trick)
    features['has_at_symbol_in_url'] = 1 if any("@" in url for url in urls) else 0

    return features

# Test it!
#sample = "Your account is suspended! Log in here: http://192.168.1.1/login"
#print(extract_features(sample))