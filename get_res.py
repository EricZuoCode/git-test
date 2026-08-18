import requests

def get():
    res = requests.get('https://www.baidu.com/', timeout=1)
    return (res.text)
