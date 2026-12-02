# ISP: Interface Segregation Principle

# Example: Bad Design
class Worker:
    def work(self):
        pass

    def eat(self):
        pass

    def sleep(self):
        pass

class Robot(Worker):
    def work(self):
        print("robot working")

    def eat(self):
        pass

    def sleep(self):
        pass

"""
A robot doesn't eat or sleep, but our design forces it to
implement those methods. 

Solution - Apply ISP by splitting the large interface into smaller interfaces
"""

class Workable:
    def work(self):
        pass

class Eatable:
    def eat(self):
        pass

class Sleepable:
    def sleep(self):
        pass


class Human(Workable, Eatable, Sleepable):
    def work(self):
        pass

    def eat(self):
        pass

    def sleep(self):
        pass

class Robot(Workable):
    def work(self):
        print("Robot working") 


