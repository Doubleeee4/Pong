from turtle import  Turtle



class Player(Turtle):
    def __init__(self):
        super().__init__("square")
        self.shapesize(1, 4)
        self.color("white")
        self.pu()
        self.setheading(90)

    def move_to_correct_location(self, which_player):
        if which_player == 1:
            self.goto(-590, 0)
        elif which_player == 2:
            self.goto(590, 0)
        else:
            print("player setup error, invalid input for \'def move_to_correct_location\'")

    def go_up(self):
        if self.ycor() < 300:
            self.sety(self.ycor() + 8)

    def go_down(self):
        if self.ycor() > -300:
            self.sety(self.ycor() - 8)

player_1 = Player()
player_2 = Player()