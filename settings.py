import os
import random
from collections import deque
import pygame

# Folder this file lives in, so assets load no matter where the game is started from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def asset(path):
    """Return the absolute path of a file inside the game folder."""
    return os.path.join(BASE_DIR, *path.split('/'))


def load_image(path, alpha=True):
    """Load an image and convert it to the window's pixel format so blitting is fast.
    Use alpha=False for images with no transparent pixels."""
    img = pygame.image.load(asset(path))
    return img.convert_alpha() if alpha else img.convert()

# Global Variables
size = WIDTH, HEIGHT = 1120,864
TS = 32
dino_size = D_WIDTH, D_HEIGHT = TS, TS
TITLE = 'DINO MAZE'
minutes = 5
seconds = 0
milliseconds = 0

# Colors
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
yellow = pygame.Color(255, 255, 0)
blue = pygame.Color(0, 0, 255)
green = pygame.Color(0, 255, 0)
purple = pygame.Color(143, 0, 255)

# Create the window before loading images: convert() needs a display to convert to.
pygame.init()
screen = pygame.display.set_mode(size)
pygame.display.set_caption(TITLE)


########################################### Background Images
background = load_image('sprites/background/backg.png', alpha=False)
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
background_rect = background.get_rect(topleft=(0,0))

########################################### Game Music
pygame.mixer.init()
pygame.mixer.music.load(asset('music_and_sounds/intro.wav'))
pygame.mixer.music.set_volume(0.05)
pygame.mixer.music.play(-1)  # loop forever

########################################### Game Sound FX
collect = pygame.mixer.Sound(asset('music_and_sounds/collect.wav'))
collect.set_volume(0.02)

enemyCollect = pygame.mixer.Sound(asset('music_and_sounds/enemycollect.wav'))
enemyCollect.set_volume(0.02)

button = pygame.mixer.Sound(asset('music_and_sounds/button.wav'))
button.set_volume(0.02)

walk = pygame.mixer.Sound(asset('music_and_sounds/jump.wav'))
walk.set_volume(0.05)

gamewin = pygame.mixer.Sound(asset('music_and_sounds/gamewin.wav'))
gamewin.set_volume(0.02)

gameover = pygame.mixer.Sound(asset('music_and_sounds/gameover.wav'))
gameover.set_volume(0.02)

########################################### Dino player Sprite
dinoimg = load_image('sprites/dino/dino.png')
dinoimg = pygame.transform.scale(dinoimg, (dino_size))

########################################### Mushroom Sprite
mush1 = load_image('sprites/dino/mushroom1.png')
mush1 = pygame.transform.scale(mush1, (dino_size))

########################################### Computer Player Sprite
enemy = load_image('sprites/dino/enemy.png')
enemy = pygame.transform.scale(enemy, (dino_size))

########################################### Wall Player Sprite
block = load_image('sprites/dino/black.png', alpha=False)
block = pygame.transform.scale(block, (dino_size))

###########################################  GameOver function
lost = load_image('sprites/GO.png')
lost_rect = lost.get_rect(center=(WIDTH//2, HEIGHT//2))

###########################################  Winner function
winnerp = load_image('sprites/winner.png')
winnerp_rect = winnerp.get_rect(center=(WIDTH//2, HEIGHT//2))

###########################################  Game Intro Page Images
menutitle = load_image('sprites/dinomaze.png')
menutitle_rect = menutitle.get_rect(midtop=(WIDTH//2, TS*6))

pressSB = load_image('sprites/pressSB.png')
pressSB_rect = pressSB.get_rect(center=(WIDTH//2, TS*15))

########################################## Instruction Page Images 
instructionspg = load_image('sprites/gameinst.png')
instructionspg_rect = instructionspg.get_rect(midtop=(WIDTH//2, TS))

rules = load_image('sprites/keys/help.png')
rules_rect = rules.get_rect(midtop=(WIDTH//2 , TS*4 + 50))

move = load_image('sprites/keys/move.png')
move_rect = move.get_rect(center=(WIDTH//2, HEIGHT//2 - TS))

arrows = load_image('sprites/keys/arrows.png')
arrows = pygame.transform.scale(arrows, (225, 150))
arrows_rect = arrows.get_rect(midright=(WIDTH//2, HEIGHT//2+TS*4))

wasd = load_image('sprites/keys/wasd.png')
wasd = pygame.transform.scale(wasd, (225, 150))
wasd_rect = wasd.get_rect(midleft=(WIDTH//2, HEIGHT//2+TS*4))

startenter = load_image('sprites/keys/enterStart.png')
startenter_rect = startenter.get_rect(center=(WIDTH//2, HEIGHT//2+(TS*10)))

########################################## Maze for player to beat
# Creates Random mazes 
# Creates a board filled all B's
def generateFilledMaze(rows, cols):
    maze = []
    for row in range(0, rows):
        next_row = []
        for col in range(0, cols):
            next_row.append("B")
        maze.append(next_row)
    return maze

# Depth-First-Search Maze Algorithm
# Random spot is chosen on the board and recursion is used to create the random maze
def createMaze(maze): 
    count = 25   
    start_row = (random.randint(0, (len(maze) - 3)//2)) * 2 + 1
    start_col = (random.randint(0, (len(maze[start_row]) - 3)//2)) * 2 + 1
    maze[start_row][start_col] = " "
    createMazeHelper(maze, start_row, start_col)

    for row in range(1, len(maze) -1):
        for col in range(1, len(maze[row])-1):
            if maze[row][col] == " ":
                walls = 0
                if maze[row +1][col] == 'B':
                    walls += 1
                if maze[row -1][col] == 'B':
                    walls += 1
                if maze[row][col +1] == 'B':
                    walls += 1
                if maze[row][col-1]  == 'B':
                    walls += 1
                if walls == 3 and count >= 1:  # this will add 25 Mushrooms to maze
                    maze[row][col] = 'M'
                    count -= 1

#Helper function recursion
def createMazeHelper(maze, r, c):
    # 0 is North (up), 1 is East (right), 2 is South (down), 3 is West (left)
    dirs = [0, 1, 2, 3]
    random.shuffle(dirs)
    for dir in dirs:
        next_r = r
        next_c = c
        if dir == 0:
            next_r -= 2
        if dir == 1:
            next_c += 2
        if dir == 2:
            next_r += 2
        if dir == 3:
            next_c -= 2

        if next_r > 0 and next_r < len(maze) - 1 and next_c > 0 and next_c < len(maze[next_r]):
            if maze[next_r][next_c] == 'B':
                maze[next_r][next_c] = " "
                maze[(r+next_r)//2][(c+next_c)//2] = " "
                createMazeHelper(maze, next_r, next_c)

#function that randomizes the maze exit location and makes sure there is no wall or mushroom next to exit 
def finalizeMaze(source_maze):
    rad = random.randint(0, (len(source_maze)- 2))
    if source_maze[rad][len(source_maze[rad])-2] == "B" or source_maze[rad][len(source_maze[rad])-2] == "M":
        if source_maze[1][len(source_maze[1])-2] == "B" or source_maze[1][len(source_maze[1])-2] == "M":
            finalizeMaze(source_maze)
        else:
            source_maze[1][len(source_maze[1]) - 1] = "F"
            if source_maze[1][len(source_maze[1]) - 2] == "M":
                source_maze[1][len(source_maze[1]) - 2] = " "      
    else:
        if source_maze[1][len(source_maze[1]) - 2] == "M":
                source_maze[1][len(source_maze[1]) - 2] = " "
        source_maze[rad][len(source_maze[rad])-1] = "F"

    final_maze = []
    for row in range(0, len(source_maze)):
        next_row = ''
        for col in range(0, len(source_maze[row])):
            next_row += source_maze[row][col]
        final_maze.append(next_row)
    return final_maze


# Breadth-First Search used by the Enemy: finds the shortest route from start to the
# nearest square where is_target(row, col) is True. Walls ("B") and the exit ("F") are skipped.
# Returns the moves as a string of directions (0 up, 1 right, 2 down, 3 left),
# or '' if no target can be reached.
def bfs(maze, start, is_target):
    steps = ((-1, 0, "0"), (0, 1, "1"), (1, 0, "2"), (0, -1, "3"))
    visited = {start}
    queue = deque([(start[0], start[1], "")])
    while queue:
        row, col, path = queue.popleft()
        if is_target(row, col):
            return path
        for d_row, d_col, move in steps:
            nxt = (row + d_row, col + d_col)
            if nxt not in visited and maze[nxt[0]][nxt[1]] not in ("B", "F"):
                visited.add(nxt)  # mark when queued, so no square is queued twice
                queue.append((nxt[0], nxt[1], path + move))
    return ""
