class 会员:
    def __init__(self, 姓名, 年龄, 性别, 折扣=1):
        self.姓名 = 姓名
        self.年龄 = 年龄
        self.性别 = 性别
        self.积分 = 0
        self.折扣 = 折扣

    def 签到(self):
        print(f"{self.姓名}签到成功")

    def 消费(self, 账单):
        self.积分 += 账单 * self.折扣
        print(f"{self.姓名}账单{账单}元，折扣{self.折扣},实付{int(账单*self.折扣)}元，获得积分{int(self.积分)}")

    def 兑换礼品(self, 礼品, 所需积分):
        if self.积分 >= 所需积分:
            self.积分 -= 所需积分
            print(f"{self.姓名}成功兑换{礼品}，剩余积分{int(self.积分)}")
        else:
            print(f"{self.姓名}积分不足,无法兑换{礼品}")

    def 增加积分(self, n):
        self.积分 += int(n)
        print(f"{self.姓名}增加积分{n},当前积分{int(self.积分)}")


class VIP会员(会员):
    def __init__(self, 姓名, 年龄, 性别, 折扣=0.8):
        super().__init__(姓名, 年龄, 性别, 折扣)
        # 消费不重写：父类方法用 self.折扣 自动适配


if __name__ == "__main__":
    普通会员 = 会员("张三", 30, "男")
    vip = VIP会员("李四", 28, "女")
    普通会员.签到()
    普通会员.消费(1000)
    vip.签到()
    vip.消费(1000)
    普通会员.兑换礼品("vivo手机", 500)
    vip.兑换礼品("苹果电脑", 800)
    普通会员.增加积分(200)