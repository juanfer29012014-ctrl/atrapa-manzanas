import random

width = 800
height = 600  

steve = actor("pixil-frame-0(3)")
zombie = actor("pixil-frame-0(4)")
manzana = actor("")

score = 0
game_over = False

def reset_manzana():
  manzana.pos = (random.randint(50,width - 50),0)
def reset_zombie():
  zombie.pos = (random.randint(50,width - 50),0)

reset_manzana()
reset_zombie()

def draw():
   screen.clear()
   screen.fill(30,30,40)

   steve.draw
   zombie.draw 
   manzana.draw

screen.draw.text(f"puntos: {score}",(10,10), fontsize=40,color="white")

if game_over:
    screen.draw.text(
    "game over",
    center=(width//2, height//2),
    fontsize=80,
    color="red"    
    )
def update():
    global score,game_over
    if game_over:
        if keyboartd.r:
            game_over = False
            reset_manzana      
            reset_zombie
            score = 0
        return

if keyboard.left:
    steve.x -= 5
if keyboard.right:
    steve.x -= 5

if steve.x < 40:
   steve.x = 40
if steve.x > WIDTH - 40:
  steve.x = WIDTH - 40

move_manzana()
move_zombie()

check_collision()

def move_manzana():
    manzana.y += 4
    if manzana.y > height:
        reset_manzana()

def move_manzana():
    zombie.y += 4
    if zombie.y > height:
        reset_zombie()

def check_collision():
    if steve.colliderect(manzana):
        score += 1
        reset_manzana()

    if steve.colliderect(zombie):
        game_over = True
        



































































