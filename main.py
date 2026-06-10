import pygame

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, speed, img):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(img), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def draw(self, surface):
        surface.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_l(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed
    def update_r(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

window = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Ping-Pong")
icon = pygame.image.load("icon.png")
pygame.display.set_icon(icon)

game = True
finished = False
clock = pygame.time.Clock()
FPS = 60

player1 = Player(30, 200, 50, 150, 5, "player1.jpg")
player2 = Player(540, 200, 50, 150, 5, "player1.jpg")
ball = GameSprite(300, 200, 50, 50, 5, "sonicBall.png")

pygame.mixer.init()
pygame.mixer.music.load("hydro city.mp3")
pygame.mixer.music.play(-1)

pygame.font.init()
font = pygame.font.Font(None, 36)
lose1 = font.render("Player 1 a perdido!", True, (100, 0, 0))
lose2 = font.render("Player 2 a perdido!", True, (100, 0, 0))

speed_x = 3
speed_y = 3
bg = pygame.transform.scale(pygame.image.load("icon.png"), (600, 500))
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    if not finished:
        window.blit(bg, (0, 0))
        player1.draw(window)
        player2.draw(window)
        ball.draw(window)

        player1.update_l()
        player2.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if pygame.sprite.collide_rect(player1, ball) or pygame.sprite.collide_rect(player2, ball):
            speed_x *= -1
            speed_y *= -1
        if ball.rect.y <= 0 or ball.rect.y >= 450:
            speed_y *= -1
        if ball.rect.x <= 0:
            finished = True
            window.blit(lose1, (200, 200))
            finished = True
        if ball.rect.x >= 600:
            finished = True
            window.blit(lose2, (200, 200))


        pygame.display.update()
        clock.tick(FPS)
