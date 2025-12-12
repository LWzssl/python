ok_account = "18518508719"
ok_password = "root"


account = input("请输入登录账号: ")
password = input("请输入登录密码: ")


if account == ok_account and password == ok_password:
    print("登录成功")
    print("进入B站首页")
else:
    print("登录失败，请重新的登录")
