from turtle import Turtle
from scoreboard import score_board
from player import player_1, player_2
class Ball(Turtle):
    def __init__(self):
        super().__init__("square")
        self.pu()
        self.color("white")
        self.new_x = 12
        self.new_y = 10
    def move_ball(self):
        self.goto(self.xcor() + self.new_x, self.ycor() + self.new_y)
        if self.ycor() > 320 or self.ycor() < -320:
            self.new_y *= -1
        if self.xcor() > 700:
            self.new_x *= -1
            self.new_y *= -1
            self.goto(0,0)
            score_board.update_score_on_left()
        if self.xcor() < -700:
            self.new_x *= -1
            self.new_y *= -1
            self.goto(0,0)
            score_board.update_score_on_right()
        if -580 > self.xcor() > -600 and self.distance(player_1) < 70:
            self.new_x *= -1
        if 600 > 580 < self.xcor() < 600 and self.distance(player_2) < 70:
            self.new_x *= -1








