"""
LSP: Clients should not be forced to depend on interfaces they don't use.

You are designing a common OfficeWorker interface.

It requires three capabilities:
- work()
- eat()
- sleep()

Your office has two workers:
1. HumanWorker
2. RobotWorker

Implement the interface and both classes.
"""

class OfficeWorker:
    def work(self):
        pass

    def eat(self):
        pass

    def sleep(self):
        pass

class HumanWorker(OfficeWorker):
    pass

class RobotWorker(OfficeWorker):
    pass

"""
I notice immediately that Human has the interface of work eat and sleep wherear robot has only work
By inheriting from OfficeWorker I will be violating the LSP as well, so we can use LSP too but for demo
I will segreagte the methods work, eat, sleep into separate classes aka separate interface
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

class HumanWorker(Workable, Eatable, Sleepable):
    pass

class RobotWorker(Workable):
    pass
