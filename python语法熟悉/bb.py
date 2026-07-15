import requests

APIKEY = "e02e52b73422b54fbda32ed87772e785"

url = "https://lubansms.com/v2/api/getBalance"
params = {"apikey": APIKEY}

r = requests.get(url, params=params, timeout=15)

print("状态码:", r.status_code)
print("原始返回:", r.text)

try:
    data = r.json()
    print("JSON:", data)

    if data.get("code") == 0:
        print("apikey 正确")
        print("余额:", data.get("balance"))
    else:
        print("apikey 可能错误:", data.get("msg"))
except Exception as e:
    print("不是 JSON 返回:", e)