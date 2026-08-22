import requests

def get_res1():
    res = requests.get('https://www.baidu.com/', timeout=1)
    return (res.text)

def get_res2():
    res = requests.get('https://www.baidu.com/', timeout=1)
    return (res.text)