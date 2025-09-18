import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("A Girl")

pen = turtle.Turtle()
pen.speed(10)

# ========= ALL FUNCTION ==========
# function to draw circle
def draw_circle(color, x, y, r):
    pen.up()
    pen.goto(x, y - r)
    pen.down()
    pen.fillcolor(color)
    pen.begin_fill()
    pen.circle(r)
    pen.end_fill()

# function to draw rectangle
def draw_rect(color, x, y, w, h, angle=0):
    pen.up()
    pen.goto(x - w/2, y + h/2)
    pen.setheading(angle)  
    # pen.down()
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

# Function to draw a triangle (body shape)
def draw_body(x, y, size, color="red"):
    pen.up()
    pen.goto(x, y)
    pen.down()
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(size)
        pen.right(120)
    pen.end_fill()

# Function to draw an second triangle (body shape)
def draw_body_inverted(x, y, size, color="blue"):
    pen.up()
    pen.goto(x, y)
    pen.setheading(0)   
    # pen.down()
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(size)
        pen.left(120)  
    pen.end_fill()

# Function to draw an Arm Left + Right (Arm shape)
def draw_arm(pen, x, y, side="right", width=20, length=100, color="bisque", hand_radius=15, adjust_angle=0, shift_x=0):
    pen.up()
    pen.goto(x + shift_x, y) 
    pen.down()
    pen.fillcolor(color)
    pen.begin_fill()

    # Choose angle based on side
    if side == "right":
        angle = -60 + adjust_angle   
    else:
        angle = -150 + adjust_angle  

    # Draw slanted rectangle
    pen.setheading(angle)
    for _ in range(2):
        pen.forward(length)    
        pen.right(90)
        pen.forward(width)    
        pen.right(90)

    pen.end_fill()

    # === Draw hand (circle) at rectangle tip ===
    pen.up()
    pen.setheading(angle)     
    pen.forward(length)        
    pen.right(90)
    pen.forward(width / 2)    
    pen.down()

    pen.fillcolor(color)
    pen.begin_fill()
    pen.circle(hand_radius)    
    pen.end_fill()

# Function to draw an Leg Left + Right (leg shape)
def draw_leg(pen, x, y, color="light blue", outline="black", foot_radius=15):
    pen.up()
    pen.goto(x, y)
    pen.setheading(-90)  
    pen.down()
    pen.fillcolor(color)
    pen.pencolor(outline)
    pen.pensize(3)

    # Draw rectangle (leg) 
    pen.begin_fill()
    for _ in range(2):
        pen.forward(100) 
        pen.right(90)
        pen.forward(30)   
        pen.right(90)
    pen.end_fill()

    # Draw circle (leg) at bottom
    pen.up()
    pen.setheading(-90)     
    pen.forward(100)         
    pen.right(90)
    pen.forward(15)          
    pen.down()
    pen.fillcolor("bisque")
    pen.begin_fill()
    pen.circle(foot_radius)
    pen.end_fill()

# Function to draw an autograph
def draw_autograph(name="Anu Bharti", x=100, y=-250, color="white"):
    pen.up()
    pen.goto(x, y)   
    pen.color(color)
    pen.write(name, font=("Brush Script MT", 36, "italic"))
    pen.down()


# ========= ALL FUNCTION CALL ==========
# ==== Hat ====
draw_circle("#360808", 0, 100, 100)  

# ==== Hat crown ====
draw_circle("#360808", 0, 140, 80)

# ==== Face ====
draw_circle("bisque", 0, 80, 70)

# ==== Eyes ====
draw_circle("white", -30, 110, 15)
draw_circle("white", 30, 110, 15)
draw_circle("black", -30, 110, 7)
draw_circle("black", 30, 110, 7)

# ==== Smile ====
pen.up()
pen.goto(-30, 70)
pen.setheading(-60)
pen.down()
pen.width(3)
pen.circle(40, 120)  

# ==== Neck ====
draw_rect("bisque", 0, -50, 40, -130) 
  
# ==== Body ====
draw_body(-75, -30, 150, "#9e7316") 

#  ==== Body Second Triangle ====
draw_body_inverted(-75, -160, 150, "#9e7316") 

# ==== Right arm ====
draw_arm(pen, 75, -30, side="right", width=20, length=100, color="bisque", hand_radius=15)

# ==== Left arm ====
draw_arm(pen, -100, -50, side="left", width=20, length=100, color="bisque", hand_radius=15, adjust_angle=15, shift_x=42)

# ==== left leg ====
draw_leg(pen, -10, -160, "#2304BE", "black")

# ==== right leg ====
draw_leg(pen, 40, -160, "#2304BE", "black")

#  ==== autograph ====
draw_autograph("Made by Anu Bharti 😊", 100, -250, "white")

pen.hideturtle()
turtle.done()





