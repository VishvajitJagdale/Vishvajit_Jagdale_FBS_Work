# 1.import demo Direct Import
import Packages.module1
Packages.module1.demo1()


# 2. from module name import member
from Packages.module1 import demo1 
demo1()

# 3.from module name import members
from Packages.module2 import demo2
demo2()


# 4.from module name import all
from Packages.module2 import *
demo2()
print(m2)


# 5. By alice name
import Packages.module2 as d
d.demo2()
