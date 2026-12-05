import sys
import time
import pygame
from settings import *

# The window (screen) is created in settings.py, before the images load

# Holding a key down repeats the move: first repeat after 200 ms, then every 32 ms
pygame.key.set_repeat(200, TS)

# Fonts are created once here, not on every frame
score_font = pygame.font.SysFont('roboto', 50)
end_score_font = pygame.font.SysFont('roboto', 75)
timer_font = pygame.font.SysFont('roboto', 50)

# AI difficulty: the AI moves when a random roll beats this number, so lower = faster AI.
# E/M/H are shown on the instructions screen; Enter is an unlisted in-between level.
DIFFICULTY = {
    ord('e'): 24,           # Easy
    ord('m'): 16,           # Medium
    pygame.K_RETURN: 8,     # Medium-hard (unlisted)
    ord('h'): 1,            # Hard
}

# Close the window and exit the program cleanly
def quitGame():
    pygame.quit()
    sys.exit()

def clearSprites():
    dinos.clear(screen, background)
    mushrooms.clear(screen, background)
    enemies.clear(screen, background)
    walls.clear(screen, background)
    pygame.display.flip()

# Player Class Dino
class Dino(pygame.sprite.Sprite):
    def __init__(self, pos, maze):
        super().__init__(dinos)
        self.maze = maze
        self.image = dinoimg
        self.rect = self.image.get_rect(topleft=pos)
        self.row = 1
        self.col = 1

    # Lets the player move around the screen
    def move(self, dino_row, dino_col):
        if dino_row != 0:
            self.move_SA(dino_row, 0)
        if dino_col != 0:
            self.move_SA(0, dino_col)

    # Dino can't walk through walls: this stops him if there is a barrier
    def move_SA(self, dino_row, dino_col):
        self.row += dino_row
        self.col += dino_col
        if self.maze[self.row][self.col] == 'B':
            self.row -= dino_row
            self.col -= dino_col
        self.rect.x = self.col * TS
        self.rect.y = self.row * TS

# Character Enemy class
class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, maze):
        super().__init__(enemies)
        self.maze = maze
        self.image = enemy
        self.rect = self.image.get_rect(topleft=pos)
        self.row = 1
        self.col = len(maze[self.row]) - 2
        self.move_counter = 0
        self.move_SA(0, 0)

    # Lets the enemy move around the screen
    def move(self, enemy_row, enemy_col):
        if enemy_row != 0:
            self.move_SA(enemy_row, 0)
        if enemy_col != 0:
            self.move_SA(0, enemy_col)

    # Enemy can't walk through walls or onto the exit
    def move_SA(self, enemy_row, enemy_col):
        self.row += enemy_row
        self.col += enemy_col
        if self.maze[self.row][self.col] == 'B' or self.maze[self.row][self.col] == 'F':
            self.row -= enemy_row
            self.col -= enemy_col
        else:
            self.move_counter = 0
        self.rect.x = self.col * TS
        self.rect.y = self.row * TS

# Mushroom Class
class Mushroom(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__(mushrooms)
        self.image = mush1
        self.rect = self.image.get_rect(topleft=pos)

class Wall(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__(walls)
        self.rect = pygame.Rect(pos[0], pos[1], TS, TS)
        self.image = block

# function to show the player's score during the game (top left) or on the end screen (centered)
def showScore(during_game=True):
    if during_game:
        Ssurf = score_font.render("P1 SCORE: {0}".format(SCORE), True, green)
        screen.blit(Ssurf, Ssurf.get_rect(topleft=(0, 0)))
    else:
        Ssurf = end_score_font.render("P1 SCORE: {0}".format(SCORE), True, blue)
        screen.blit(Ssurf, Ssurf.get_rect(center=(WIDTH//2, HEIGHT//2+TS*4)))

# function to show the AI's score during the game (bottom left)
def showScoreP2():
    Ssurf = score_font.render("P2 SCORE: {0}".format(SCOREP2), True, yellow)
    screen.blit(Ssurf, Ssurf.get_rect(bottomleft=(0, HEIGHT+3)))

# function to show the countdown timer during the game
def timer():
    Tsurf = timer_font.render("TIMER {}:{:02d}".format(minutes, seconds), True, red)
    screen.blit(Tsurf, Tsurf.get_rect(topleft=(HEIGHT+(TS*2), 0)))

# function to show the win or game over screen and the score for 5 seconds
def endScreen(won):
    clearSprites()
    screen.fill(black)
    if won:
        gamewin.play()
        screen.blit(winnerp, winnerp_rect)
    else:
        gameover.play()
        screen.blit(lost, lost_rect)
    showScore(during_game=False)
    pygame.display.flip()
    time.sleep(5)

# function to show the Instruction page 2 of 3; returns the chosen AI difficulty
def instructions():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key in DIFFICULTY:
                    button.play()
                    return DIFFICULTY[event.key]
                if event.key == pygame.K_ESCAPE:
                    quitGame()
            if event.type == pygame.QUIT:
                quitGame()

        # PNG imgs on instruction screen
        screen.fill(black)
        screen.blit(background, background_rect)
        screen.blit(instructionspg, instructionspg_rect)
        screen.blit(rules, rules_rect)
        screen.blit(startenter, startenter_rect)
        screen.blit(move, move_rect)
        screen.blit(arrows, arrows_rect)
        screen.blit(wasd, wasd_rect)
        pygame.display.flip()

# function to show the title page 1 of 3
def game_intro():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    button.play()
                    return
                if event.key == pygame.K_ESCAPE:
                    quitGame()
            if event.type == pygame.QUIT:
                quitGame()

        # PNG imgs on game intro screen
        screen.fill(black)
        screen.blit(background, background_rect)
        screen.blit(menutitle, menutitle_rect)
        screen.blit(pressSB, pressSB_rect)
        pygame.display.flip()

# Removes a collected mushroom from the maze map and its sprite group
def collectMushroom(row, col, collector_group):
    maze[row] = maze[row][:col] + " " + maze[row][col + 1:]
    pygame.sprite.groupcollide(collector_group, mushrooms, False, True)

# function to play the game page 3 of 3
# Returns True if the player quit, False when a round ends (win or loss) so the game restarts
def gameloop(ran):
    global milliseconds, seconds, minutes
    global SCORE, SCOREP2
    clock = pygame.time.Clock()
    while True:
        # draw the board, players, mushrooms and walls
        screen.fill(white)
        pygame.draw.rect(screen, blue, final_mushroom)
        pygame.draw.rect(screen, yellow, final_mushroom, 4)
        dinos.draw(screen)
        mushrooms.draw(screen)
        enemies.draw(screen)
        walls.draw(screen)
        showScore()
        showScoreP2()

        # update the timer
        if seconds == 0:
            minutes -= 1
            seconds = 59
        if milliseconds > 1000:
            seconds -= 1
            milliseconds -= 1000
        timer()
        milliseconds += clock.tick_busy_loop(60)
        pygame.display.flip()

        # player loses if timer reaches 0
        if minutes == 0 and seconds == 0:
            endScreen(won=False)
            return False

        # AI turn: the longer it waits, the more likely it moves
        playerPC.move_counter += 1
        roll = random.randint(0, playerPC.move_counter)
        if roll > ran:
            # head for the nearest mushroom; once they're all gone, chase the player
            enemy_pos = (playerPC.row, playerPC.col)
            path = bfs(maze, enemy_pos, lambda r, c: maze[r][c] == "M")
            if path == '':
                path = bfs(maze, enemy_pos, lambda r, c: (r, c) == (player.row, player.col))
            der = int(path[0]) if path else -1

            if der == 0:    # up
                playerPC.move(-1, 0)
            if der == 1:    # right
                playerPC.move(0, 1)
            if der == 2:    # down
                playerPC.move(1, 0)
            if der == 3:    # left
                playerPC.move(0, -1)

            if maze[playerPC.row][playerPC.col] == "M":
                collectMushroom(playerPC.row, playerPC.col, enemies)
                enemyCollect.play()
                SCOREP2 += 1

        # move the player with the arrow or WASD keys
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == ord('w'):
                    player.move(-1, 0)
                if event.key == pygame.K_DOWN or event.key == ord('s'):
                    player.move(1, 0)
                if event.key == pygame.K_LEFT or event.key == ord('a'):
                    player.move(0, -1)
                if event.key == pygame.K_RIGHT or event.key == ord('d'):
                    player.move(0, 1)
                if event.key == pygame.K_ESCAPE:
                    return True

        if maze[player.row][player.col] == "M":
            collectMushroom(player.row, player.col, dinos)
            collect.play()
            SCORE += 1

        # if the AI and the player meet, the player loses
        if player.rect.colliderect(playerPC.rect):
            endScreen(won=False)
            return False

        # At the exit the player wins only with MORE mushrooms than the AI
        if player.rect.colliderect(final_mushroom):
            endScreen(won=SCORE > SCOREP2)
            return False

# playing again after a win or loss
quitting = False
while not quitting:
    # creates the sprite groups
    dinos = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    mushrooms = pygame.sprite.Group()
    walls = pygame.sprite.Group()

    # generate the random maze
    maze = generateFilledMaze(27, 35)
    createMaze(maze)
    maze = finalizeMaze(maze)

    # creates the players
    player = Dino((TS, TS), maze)
    playerPC = Enemy((TS, TS), maze)
    SCORE = 0
    SCOREP2 = 0
    minutes, seconds, milliseconds = 5, 0, 0

    # Parse the maze. B = wall, F = exit, M = mushrooms
    for y, row in enumerate(maze):
        for x, tile in enumerate(row):
            if tile == "B":
                Wall((x * TS, y * TS))
            if tile == "F":
                final_mushroom = pygame.Rect(x * TS, y * TS, TS, TS)
            if tile == "M":
                Mushroom((x * TS, y * TS))

    game_intro()
    ran = instructions()
    quitting = gameloop(ran)

pygame.quit()
