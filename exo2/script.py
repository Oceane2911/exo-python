import sys
sys.path.append("./student")
from student import notation
from student import subscription

notation.add_note(3,15)
notation.remove_note(3,16)

subscription.register_student(5,'Weasly', "Fred",6)
subscription.unregister_student(5,'Weasly', "Fred",6)