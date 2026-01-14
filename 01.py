# 类继承：人力系统
# 全职Full，月薪，兼职Part，日薪，都计算月薪

class Person:
    def __init__(self, name, person_id):
        self.name = name
        self.person_id = person_id

    def get_person_info(self):
        print(f"{self.name}'s ID is {self.person_id}")

class Full(Person):
    def __init__(self, name, person_id, monthly):
        super().__init__(name, person_id)
        self.monthly = monthly

    def cal(self):
        print(f"{self.name}'s monthly salary is {self.monthly}")

class Part(Person):
    def __init__(self, name, person_id, daily, workdays):
        super().__init__(name, person_id)
        self.daily = daily
        self.workdays = workdays

    def cal(self):
        salary = self.daily * self.workdays
        print(f"{self.name}'s monthly salary is {salary}")

zhangsan = Full("张三", "1001", 10000)
lisi = Part("李四", "1002", 259, 28)
zhangsan.cal()
lisi.cal()