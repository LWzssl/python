# 根据用户输入的年份，判断这一年是闰年还是平年
# 非整百年份，且能被4整除的年份是闰年
# 整百年份，被400整除的才是闰年


year = int(input("请输入你要判断的年份："))

# # 判断年份是不是整百年份
# if year % 10 == 0 and year % 400 == 0:
#     print("这个年份是闰年")
# elif year % 10 != 0 and year % 4 == 0:
#     print("这个年份是闰年")
# else:
#     print("这个年份不是闰年")
# 代码优化
if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
    print(f"{year}是闰年")
else:
    print(f"{year}是平年")
