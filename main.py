import sys
import pygame
import random

#############
# Initialize
#############
pygame.init()

width = 800
height = 600
size = (width, height)

# Define black for painting the screen
black = (0, 0 ,0)

# Set the sice of your screen
screen = pygame.display.set_mode(size)

# Set the title og your screen
pygame.display.set_caption("Yoshi Click")

# Set game over false
gameOver = False

################
# Sprites Logic
################

# Establish Sprites
egg = pygame.image.load("Yoshi_Egg.png")
star = pygame.image.load("Star.png")

# Scale Sprites
egg = pygame.transform.smoothscale(egg, (60, 80))
star = pygame.transform.smoothscale(star, (50, 50))

# ----------- STAR VARIABLES -----------
# Star positions
starX = 350
starY = 250

# Star conditions
starVisible = False
starActive = False

# Star Power Up Effect and Wait Times
starWaitTime = 10000
starEffectTime = 5000

# Establish timer when star is created
starTimer = pygame.time.get_ticks()

# ----------- EGG VARIABLES -----------
# startX, startY, and speed of eggs
iterator = 0
numOfEggs = 7
startX = []
startY = []
speed = []

# ----------- REPLAY SCREEN VARIABLES -----------
# Replay screen Set up
replayScreen = False
# Font
bigFont = pygame.font.SysFont(None, 200)
playAgainText = bigFont.render("Play Again?", True, (0, 200, 0))
paX = width/2 - playAgainText.get_rect().width/2

# Setting up YES/NO Text
smallFont = pygame.font.SysFont(None, 100)
yesText = smallFont.render("YES", True, (0, 200, 0))
yesX = width/4 - yesText.get_rect().width/2
noText = smallFont.render("NO", True, (0, 200, 9))
noX = width - width/4 - yesText.get_rect().width/2

# The loop to set up chickens
while iterator < numOfEggs:
    startX.append(random.randint(0, width - egg.get_width() + 1))
    startY.append(0 - random.randint(egg.get_width(), egg.get_width() *2))
    speed.append(0.08)
    iterator += 1
 
    replayScreen = False

################## 
# MAIN Game Loop
##################

while gameOver == False:
    # Event to quit application
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameOver = True
            
    # --------- STAR TIMER LOGIC ----------
    currentTime = pygame.time.get_ticks()

    # Make star appear after waiting 10 seconds
    if starVisible == False and starActive == False:
        if currentTime - starTimer >= starWaitTime:
            starX = random.randint(0, width - star.get_width())
            starY = random.randint(0, height - star.get_height())
            starVisible = True

    # Turn off star effect
    if starActive == True:
        if currentTime - starTimer >= starEffectTime:
            starActive = False
            starTimer = currentTime

            iterator = 0
            while iterator < numOfEggs:
                speed[iterator] = 0.08
                iterator += 1
            
    # Checking Clicks

    # If left click
    if pygame.mouse.get_pressed()[0]:

        #Get coordinates of mouse
        coords = pygame.mouse.get_pos()
        starClicked = False

        # If star is visible, check clicked
        if starVisible == True:
            if coords[0] >= starX and coords[0] <= starX + star.get_width() and coords[1] >= starY and coords[1] <= starY + star.get_height():

                # Hide star, activate star, reset timer
                starVisible = False
                starActive = True
                starClicked = True
                starTimer = currentTime

                # Set all eggs slower
                iterator = 0
                while iterator < numOfEggs:
                    speed[iterator] = 0.01
                    iterator += 1

        # If we haven't LOST
        if replayScreen == False and starClicked == False:

            # If the mouse's X matches an egg's
            iterator = 0
            while iterator < numOfEggs:
                if coords[0] >= startX[iterator] and coords[0] <= startX[iterator] + egg.get_width() and coords[1] >= startY[iterator] and coords[1] <= startY[iterator] + egg.get_height():

                    # Reset the egg's position and speed
                    startX[iterator] = random.randint(0, width - egg.get_width() + 1)
                    startY[iterator] = 0 - random.randint(egg.get_height(), egg.get_height() * 2)
                    if starActive == True:
                        speed[iterator] = 0.01
                    else:
                        speed[iterator] = 0.08

                    break

                iterator += 1
        else:
            # Check yes; If we click on game over screen text
            if coords[0] > yesX and coords[0] < yesX + yesText.get_rect().width and coords[1] > 450 and coords[1] < 450 + yesText.get_rect().height:
                iterator = 0
                while iterator < numOfEggs:

                    # RESET EGGS
                    startX[iterator] = random.randint(0, width - egg.get_width() + 1)
                    startY[iterator] = 0 - random.randint(egg.get_height(), egg.get_height() * 2)
                    speed[iterator] = 0.08
                    iterator += 1

                replayScreen = False

            # Check no, QUIT GAME
            if coords[0] > noX and coords[0] < noX + noText.get_rect().width and coords[1] > 450 and coords[1] < 450 + noText.get_rect().height:
                gameOver = True


    # Updating Stuff
    if replayScreen == False:
        iterator = 0
        while iterator < numOfEggs:

            # If egg height reaches bottom (greater than screen height)
            if startY[iterator] + egg.get_height() > height:
                replayScreen = True
                break
            # Otherwise, move chickens down
            startY[iterator] += speed[iterator]
            iterator += 1

    # Drawing Stuff
    if replayScreen == False:
        screen.fill(black)
        iterator = 0

        while iterator < numOfEggs:
            # Draw chickens
            screen.blit(egg, (startX[iterator], startY[iterator]))
            iterator += 1

        if starVisible == True:
            screen.blit(star, (starX, starY))
    else:
        screen.fill((200, 0, 0))

        screen.blit(playAgainText, (paX, 150))
        screen.blit(yesText, (yesX, 450))
        screen.blit(noText, (noX, 450))

    iterator = 0

    # Flips the screen and tells it to do everything again
    pygame.display.flip()

#When loop over, game quit
pygame.display.quit()
