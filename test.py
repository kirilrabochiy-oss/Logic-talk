import pygame
import sys
coin_size = 20
coins = [
	pygame.Rect(180, 480, coin_size, coin_size),
	pygame.Rect(370, 430, coin_size, coin_size),
	pygame.Rect(570, 380, coin_size, coin_size),
	pygame.Rect(720, 330, coin_size, coin_size),
	pygame.Rect(270, 280, coin_size, coin_size),
	pygame.Rect(470, 230, coin_size, coin_size),
	pygame.Rect(670, 180, coin_size, coin_size),
]

score = 0

powerup_size = 30
powerups = [
	{'rect': pygame.Rect(200, 470, powerup_size, powerup_size), 'type': 'speed'},
	{'rect': pygame.Rect(600, 170, powerup_size, powerup_size), 'type': 'jump'},
	{'rect': pygame.Rect(700, 320, powerup_size, powerup_size), 'type': 'invincible'},
]

speed_boost = False
jump_boost = False
invincible = False
invincible_timer = 0
# Enemy settings
enemy_width, enemy_height = 40, 40
enemies = [
	{'rect': pygame.Rect(350, 410, enemy_width, enemy_height), 'dir': 1},
	{'rect': pygame.Rect(550, 360, enemy_width, enemy_height), 'dir': -1},
]

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Mario Game")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Mario settings
mario_width, mario_height = 50, 50
mario_x, mario_y = 100, HEIGHT - mario_height - 50
mario_vel_x, mario_vel_y = 0, 0
GRAVITY = 1
JUMP_STRENGTH = -15
on_ground = True

platforms = [
	pygame.Rect(0, HEIGHT - 50, WIDTH, 50),
	pygame.Rect(150, 500, 120, 20),
	pygame.Rect(350, 450, 120, 20),
	pygame.Rect(550, 400, 120, 20),
	pygame.Rect(700, 350, 80, 20),
	pygame.Rect(250, 300, 100, 20),
	pygame.Rect(450, 250, 100, 20),
	pygame.Rect(650, 200, 100, 20),
]

goal_flag = pygame.Rect(750, 150, 30, 80)

clock = pygame.time.Clock()

running = True
while running:
	clock.tick(60)
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_SPACE and on_ground:
				mario_vel_y = JUMP_STRENGTH
				on_ground = False


	keys = pygame.key.get_pressed()
	base_speed = 5
	if speed_boost:
		base_speed = 9
	mario_vel_x = 0
	if keys[pygame.K_LEFT]:
		mario_vel_x = -base_speed
	if keys[pygame.K_RIGHT]:
		mario_vel_x = base_speed


	mario_x += mario_vel_x
	mario_y += mario_vel_y
	mario_vel_y += GRAVITY


	mario_rect = pygame.Rect(mario_x, mario_y, mario_width, mario_height)
	on_ground = False
	for plat in platforms:
		if mario_rect.colliderect(plat) and mario_vel_y >= 0:
			mario_y = plat.top - mario_height
			mario_vel_y = 0
			on_ground = True

	for coin in coins[:]:
		if mario_rect.colliderect(coin):
			coins.remove(coin)
			score += 10

	for powerup in powerups[:]:
		if mario_rect.colliderect(powerup['rect']):
			if powerup['type'] == 'speed':
				speed_boost = True
			elif powerup['type'] == 'jump':
				jump_boost = True
			elif powerup['type'] == 'invincible':
				invincible = True
				invincible_timer = pygame.time.get_ticks()
			powerups.remove(powerup)


	for enemy in enemies:
		enemy['rect'].x += enemy['dir'] * 2
		if enemy['rect'].left < 350 or enemy['rect'].right > 470:
			enemy['dir'] *= -1


	screen.fill(WHITE)
	for plat in platforms:
		pygame.draw.rect(screen, GREEN, plat)
	for coin in coins:
		pygame.draw.circle(screen, (255, 223, 0), coin.center, coin.width // 2)
	for powerup in powerups:
		color = (255, 215, 0) if powerup['type'] == 'speed' else (0, 191, 255) if powerup['type'] == 'jump' else (255, 0, 255)
		pygame.draw.rect(screen, color, powerup['rect'])
	for enemy in enemies:
		pygame.draw.rect(screen, (0, 0, 0), enemy['rect'])
	pygame.draw.rect(screen, BLUE, goal_flag)
	mario_color = (255, 0, 0)
	if invincible:
		mario_color = (255, 255, 0)
	pygame.draw.rect(screen, mario_color, (mario_x, mario_y, mario_width, mario_height))
	font = pygame.font.SysFont(None, 36)
	score_text = font.render(f"Score: {score}", True, (0, 0, 0))
	screen.blit(score_text, (10, 10))
	pygame.display.flip()

	for enemy in enemies:
		if mario_rect.colliderect(enemy['rect']):
			if not invincible:
				print("Game Over! You touched an enemy.")
				pygame.time.wait(2000)
				running = False

	if jump_boost:
		JUMP_STRENGTH = -22
	else:
		JUMP_STRENGTH = -15
	if invincible and pygame.time.get_ticks() - invincible_timer > 4000:
		invincible = False

	if pygame.Rect(mario_x, mario_y, mario_width, mario_height).colliderect(goal_flag):
		print("You win!")
		pygame.time.wait(2000)
		running = False

pygame.quit()
sys.exit()
