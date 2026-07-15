# 根据用户输入的年份，判断这一年是闰年还是平年
# 非整百年份，且能被4整除的年份是闰年
# 整百年份，被400整除的才是闰年


# year = int(input("请输入你要判断的年份："))

# # 判断年份是不是整百年份
# if year % 100 == 0 and year % 400 == 0:
#     print("这个年份是闰年")
# elif year % 100 != 0 and year % 4 == 0:
#     print("这个年份是闰年")
# else:
#     print("这个年份是平年")
# 代码优化
# if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
#     print(f"{year}是闰年")
# else:
#     print(f"{year}是平年")

# 判断数字是否是偶数(不考虑0)
# numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# for number in numbers:
#     if number == 0:
#         print("请输入除0之外的数字")
#         break
#     if number % 2 == 0:
#         print(f"{number}是偶数")
#     else:
#         print(f"{number}是奇数")

""" 判断是否是三角形"""

a = int(input("请输入第一个边的边长"))
b = int(input("请输入第二个边的边长"))
c = int(input("请输入第三个边的边长"))


def isThreeJue(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        if a == b and b == c:
            return "等边"
        elif a == b or a == c or b == c:
            return "等腰"
        else:
            return "普通"
    else:
        return "不是三角形"


result = isThreeJue(a, b, c)
print(result)
