print(" Reeborg's world hurdle 1 ")
## Reeborg's is a website I used to develop some python skills using those reeborg commands
def turn_right():
    turn_left()
    turn_left()
    turn_left()
def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
while at_goal() != True:
    jump()

