# 递归
# 查找一个箱子，如果是钥匙就返回，是箱子就继续
def look_for_key(book):
    for item in book:
        if item.is_a_box():
            look_for_key(item)
        elif item.is_a_key():
            print("found the key")


# 无限倒计时
def countdown(i):
    print(i)
    if i <= 0:
        return
    else:
        countdown(i - 1)
countdown(10)
