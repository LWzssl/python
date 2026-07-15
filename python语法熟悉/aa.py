import requests
import json
import re
import time

APIKEY = "e02e52b73422b54fbda32ed87772e785"

# 两种格式都查一下
TARGET_PHONES = {
    "8283751044",
    "18283751044",
    "+18283751044",
    "1 8283751044",
    "+1 8283751044",
}

BASE_URL = "https://lubansms.com/v2/api"


def pretty(data):
    print(json.dumps(data, ensure_ascii=False, indent=2))


def get_balance():
    url = f"{BASE_URL}/getBalance"
    params = {"apikey": APIKEY}

    r = requests.get(url, params=params, timeout=15)
    print("\n========== 查询余额 ==========")
    print("请求URL:", r.url)
    print("HTTP状态:", r.status_code)
    print("原始返回:", r.text)

    try:
        data = r.json()
    except Exception:
        print("返回不是 JSON，可能网络或接口异常")
        return False

    if data.get("code") == 0:
        print("apikey 正确")
        print("余额:", data.get("balance"))
        return True

    print("apikey 可能错误:", data.get("msg"))
    return False


def normalize_phone(s):
    """只保留数字，用来兼容 +1、空格、括号等格式"""
    return re.sub(r"\D", "", str(s or ""))


def possible_keywords_from_message(message):
    """
    根据短信内容猜可用 keyword。
    注意：keywordSmsHistory 不会返回你当时用过的 keyword，只能根据短信正文反推。
    """
    if not message:
        return []

    words = re.findall(r"[A-Za-z]{3,}", message)
    chinese_words = re.findall(r"[\u4e00-\u9fff]{2,}", message)

    candidates = []

    # 常见验证码关键词优先
    priority = [
        "Claude",
        "Anthropic",
        "Your",
        "verification",
        "verify",
        "code",
        "login",
        "security",
        "passcode",
        "account",
    ]

    lower_message = message.lower()
    for p in priority:
        if p.lower() in lower_message:
            candidates.append(p)

    # 再加入短信里的英文/中文片段
    for w in words + chinese_words:
        if w not in candidates:
            candidates.append(w)

    return candidates[:10]


def get_keyword_sms_history(max_pages=10):
    print("\n========== 查询通用短信历史 keywordSmsHistory ==========")

    matched = []

    target_digits = {normalize_phone(p) for p in TARGET_PHONES}

    for page in range(1, max_pages + 1):
        url = f"{BASE_URL}/keywordSmsHistory"
        params = {
            "apikey": APIKEY,
            "page": page
        }

        r = requests.get(url, params=params, timeout=15)
        print(f"\n--- 第 {page} 页 ---")
        print("请求URL:", r.url)
        print("HTTP状态:", r.status_code)

        try:
            data = r.json()
        except Exception:
            print("原始返回:", r.text)
            print("JSON解析失败")
            break

        if data.get("code") != 0:
            print("接口返回错误:")
            pretty(data)
            break

        rows = data.get("msg", [])
        if not rows:
            print("这一页没有记录，停止。")
            break

        print(f"本页记录数: {len(rows)}")

        for item in rows:
            phone = str(item.get("phone", ""))
            phone_digits = normalize_phone(phone)
            message = item.get("message", "")
            provider = item.get("provider", "")
            t = item.get("time", "")

            # 兼容 10 位和 11 位美国号码
            is_match = (
                phone_digits in target_digits
                or phone_digits.endswith("8025526490")
            )

            if is_match:
                matched.append(item)

                print("\n找到匹配记录:")
                print("时间:", t)
                print("手机号:", phone)
                print("供应商:", provider)
                print("短信内容:", message)

                keywords = possible_keywords_from_message(message)
                print("可尝试 keyword:", keywords)

        time.sleep(0.5)

    print("\n========== 汇总 ==========")
    if not matched:
        print("没有在通用短信历史里找到这个手机号的记录。")
        print("可能原因：")
        print("1. 之前那个短信属于“验证码接收”历史 smsHistory，不是“通用短信接收”历史。")
        print("2. 手机号格式不是 8025526490 / 18025526490。")
        print("3. 历史记录页数超过 max_pages，需要把 max_pages 调大。")
    else:
        print(f"共找到 {len(matched)} 条匹配记录。")


def get_code_sms_history(max_pages=10):
    """
    这个是“验证码接收”的历史 smsHistory。
    如果你之前不是用 getKeywordNumber，而是普通验证码服务购买的号码，
    记录可能在这里。
    """
    print("\n========== 查询验证码接收历史 smsHistory ==========")

    matched = []
    target_digits = {normalize_phone(p) for p in TARGET_PHONES}

    for page in range(1, max_pages + 1):
        url = f"{BASE_URL}/smsHistory"
        params = {
            "apikey": APIKEY,
            "language": "zh",
            "page": page
        }

        r = requests.get(url, params=params, timeout=15)
        print(f"\n--- 第 {page} 页 ---")
        print("请求URL:", r.url)
        print("HTTP状态:", r.status_code)

        try:
            data = r.json()
        except Exception:
            print("原始返回:", r.text)
            print("JSON解析失败")
            break

        if data.get("code") != 0:
            print("接口返回错误:")
            pretty(data)
            break

        rows = data.get("msg", [])
        if not rows:
            print("这一页没有记录，停止。")
            break

        print(f"本页记录数: {len(rows)}")

        for item in rows:
            number = str(item.get("number", ""))
            number_digits = normalize_phone(number)

            is_match = (
                number_digits in target_digits
                or number_digits.endswith("8025526490")
            )

            if is_match:
                matched.append(item)

                print("\n找到匹配记录:")
                print("时间:", item.get("time", ""))
                print("国家:", item.get("country", ""))
                print("服务:", item.get("service", ""))
                print("号码:", number)
                print("验证码:", item.get("sms_code", ""))
                print("供应商:", item.get("provider", ""))
                print("request_id:", item.get("request_id", ""))
                print("状态:", item.get("status", ""))

        time.sleep(0.5)

    print("\n========== 汇总 ==========")
    if not matched:
        print("没有在验证码接收历史里找到这个手机号的记录。")
    else:
        print(f"共找到 {len(matched)} 条匹配记录。")


if __name__ == "__main__":
    ok = get_balance()

    if ok:
        get_keyword_sms_history(max_pages=20)
        get_code_sms_history(max_pages=20)