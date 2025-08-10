from turtle import Turtle





class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.pencolor("gray")
        self.pu()
        self.goto(0, -300)
        self.pensize(10)
        self.pd()
        self.setheading(90)
        self.left_score = 0
        self.right_score = 0

        for counter in range(1,30):
            self.forward(30)
            self.pu()
            self.forward(40)
            self.pd()

        self.pu()
        self.pencolor("white")
        self.goto(-70, 210)
        self.write(f"{self.left_score}", False, "center", ("Press Start 2P", 60, "normal"))
        self.goto(80,210)
        self.write(f"{self.right_score}", False, "center", ("Press Start 2P", 60, "normal"))
    def update_score_on_left(self):
        self.goto(-70, 210)
        self.clear()
        self.left_score += 1
        self.write(f"{self.left_score}", False, "center", ("Press Start 2P", 60, "normal"))
        self.goto(80, 210)
        self.write(f"{self.right_score}", False, "center", ("Press Start 2P", 60, "normal"))
        self.goto(0, -300)
        self.pd()
        self.pencolor("gray")
        for counter in range(1,30):
            self.forward(30)
            self.pu()
            self.forward(40)
            self.pd()
        self.penup()
        self.pencolor("white")
    def update_score_on_right(self):
        self.goto(80, 210)
        self.right_score += 1
        self.clear()
        self.write(f"{self.right_score}", False, "center", ("Press Start 2P", 60, "normal"))
        self.goto(-70, 210)
        self.write(f"{self.left_score}", False, "center", ("Press Start 2P", 60, "normal"))
        self.goto(0, -300)
        self.pd()
        self.pencolor("gray")
        for counter in range(1, 30):
            self.forward(30)
            self.pu()
            self.forward(40)
            self.pd()
        self.penup()
        self.pencolor("white")
    def win_text(self, winner):
        self.goto(0,0)
        if winner == 1:
            self.write(f"Player 1 wins!", False, "center", ("Press Start 2P", 60, "normal"))
        else:
            self.write(f"Player 2 wins!", False, "center", ("Press Start 2P", 60, "normal"))

score_board = ScoreBoard()