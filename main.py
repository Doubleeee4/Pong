from turtle import  Screen


screen = Screen()
screen.tracer(0)

from ball import Ball
from scoreboard import score_board
from player import player_1, player_2


the_ball = Ball()

player_1.move_to_correct_location(1)
player_2.move_to_correct_location(2)

screen.bgcolor("black")
screen.setup(1.0,1.0)
screen.textinput("Start playing pong", "Controls: Player 1: Press w to go up, Press s to go down. Player 2: Press the up arrow to go up, Press the down arrow to go down. Press \'OK\' to start playing. Make sure to play in fullscreen!")
keys = {"w": False, "s": False, "Up": False, "Down": False}

def press(key):
    keys[key] = True
def release(key):
    keys[key] = False

for key in keys:
    screen.onkeypress(lambda k=key: press(k), key)
    screen.onkeyrelease(lambda k=key: release(k), key)

screen.listen()

def game_loop():
    if keys["w"]:
        player_1.go_up()
    if keys["s"]:
        player_1.go_down()
    if keys["Up"]:
        player_2.go_up()
    if keys["Down"]:
        player_2.go_down()
    the_ball.move_ball()
    if score_board.left_score == 9:
        score_board.win_text(1)
        screen.exitonclick()
    if score_board.right_score == 9:
        score_board.win_text(2)
        screen.exitonclick()

    screen.update()
    screen.ontimer(game_loop, 20)

game_loop()
screen.mainloop()





