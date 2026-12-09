# -*- coding: utf-8 -*-
import pygame
import sys
import random

pygame.init()
WIDTH, HEIGHT = 700, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("小猫快跑")

SKY_COLOR = (255, 255, 255)
GROUND_COLOR = (76, 160, 60)
BLACK = (0, 0, 0)

def get_chinese_font(size):
    try:
        return pygame.font.Font("msyhbd.ttc", size)
    except:
        print("字体加载失败！")
        return pygame.font.Font(None, size)

def run_game():
    cat_x = 80
    normal_h = 40
    duck_h = 30
    cat_width = 40
    gravity = 0.8
    jump_vel = -16
    cat_vel_y = 0
    on_ground = True
    ground_y = 350

    cat_height = normal_h
    cat_y = ground_y - normal_h
    cat_pic = None

    cat_run_img = pygame.image.load("img/cat_run.png").convert_alpha()
    cat_run_img = pygame.transform.scale(cat_run_img, (40, 40))
    cat_duck_img = pygame.image.load("img/cat_duck.png").convert_alpha()
    cat_duck_img = pygame.transform.scale(cat_duck_img, (40, 30))

    bird1 = pygame.image.load("img/bird_1.png").convert_alpha()
    bird1 = pygame.transform.scale(bird1, (35, 28))
    bird2 = pygame.image.load("img/bird_2.png").convert_alpha()
    bird2 = pygame.transform.scale(bird2, (35, 28))
    bird_list_img = [bird1, bird2]

    m1 = pygame.image.load("img/mushroom_1.png").convert_alpha()
    m1 = pygame.transform.scale(m1, (24, 32))
    m2 = pygame.image.load("img/mushroom_2.png").convert_alpha()
    m2 = pygame.transform.scale(m2, (24, 32))
    m3 = pygame.image.load("img/mushroom_3.png").convert_alpha()
    m3 = pygame.transform.scale(m3, (24, 32))
    mushroom_list_img = [m1, m2, m3]

    cloud_img = pygame.image.load("img/cloud.png").convert_alpha()
    cloud_img = pygame.transform.scale(cloud_img, (50, 30))

    mushroom_list = []
    bird_list = []
    cloud_list = []
    obstacle_speed = 6

    score = 0
    clock = pygame.time.Clock()
    spawn_timer = 0
    game_start = False

    def draw_ground():
        pygame.draw.rect(screen, GROUND_COLOR, [0, ground_y, WIDTH, 50])

    def create_mushroom():
        mushroom_w = 24
        mushroom_h = 32
        mushroom_x = WIDTH
        mushroom_y = ground_y - mushroom_h
        pic = random.choice(mushroom_list_img)
        return [mushroom_x, mushroom_y, mushroom_w, mushroom_h, pic]

    def create_bird():
        bird_w, bird_h = 35, 28
        bird_x = WIDTH
        bird_y = random.randint(270, 300)
        pic = random.choice(bird_list_img)
        return [bird_x, bird_y, bird_w, bird_h, pic]

    def create_cloud():
        cloud_w, cloud_h = 50, 30
        cloud_x = WIDTH
        cloud_y = random.randint(40, 140)
        return [cloud_x, cloud_y, cloud_w, cloud_h, cloud_img]

    def show_score(s):
        font = get_chinese_font(45)
        text = font.render("分数：" + str(s), True, BLACK)
        screen.blit(text, (10, 10))

    def show_tip():
        font = get_chinese_font(30)
        tip1 = font.render("空格跳跃，↓蹲下", True, BLACK)
        tip2 = font.render("按空格开始游戏！", True, BLACK)
        screen.blit(tip1, (200, 120))
        screen.blit(tip2, (180, 170))

    def check_collision(dx, dy, dw, dh, obj):
        cx, cy, cw, ch, _ = obj
        left1, top1 = dx, dy
        right1, bot1 = dx + dw, dy + dh
        left2, top2 = cx, cy
        right2, bot2 = cx + cw, cy + ch
        if not (right1 <= left2 or left1 >= right2 or bot1 <= top2 or top1 >= bot2):
            return True
        return False

    while True:
        keys = pygame.key.get_pressed()
        if game_start:
            if on_ground and keys[pygame.K_DOWN]:
                cat_height = duck_h
                cat_y = ground_y - duck_h
                cat_pic = cat_duck_img
            else:
                cat_height = normal_h
                if on_ground:
                    cat_y = ground_y - normal_h
                cat_pic = cat_run_img

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if not game_start and event.key == pygame.K_SPACE:
                    game_start = True
                    cat_height = normal_h
                    cat_y = ground_y - normal_h
                    cat_pic = cat_run_img
                if game_start and event.key == pygame.K_SPACE and on_ground:
                    cat_vel_y = jump_vel
                    on_ground = False

        if game_start:
            if not on_ground:
                cat_vel_y += gravity
                cat_y += cat_vel_y
                if cat_y >= ground_y - normal_h:
                    cat_y = ground_y - normal_h
                    cat_vel_y = 0
                    on_ground = True

            spawn_timer += 1
            if spawn_timer > 80:
                spawn_timer = 0
                rand_num = random.randint(0, 100)
                if rand_num < 45:
                    new_mushroom = create_mushroom()
                    mushroom_list.append(new_mushroom)
                elif rand_num < 70:
                    new_bird = create_bird()
                    bird_list.append(new_bird)
                if rand_num < 30:
                    new_cloud = create_cloud()
                    cloud_list.append(new_cloud)

            new_mush = []
            for m in mushroom_list:
                m[0] -= obstacle_speed
                if m[0] + m[2] > 0:
                    new_mush.append(m)
            mushroom_list = new_mush

            new_birds = []
            for b in bird_list:
                b[0] -= obstacle_speed
                if b[0] + b[2] > 0:
                    new_birds.append(b)
                bird_list = new_birds

            new_clouds = []
            for cl in cloud_list:
                cl[0] -= obstacle_speed * 0.4
                if cl[0] + cl[2] > 0:
                    new_clouds.append(cl)
                cloud_list = new_clouds

            for m in mushroom_list:
                if check_collision(cat_x, cat_y, cat_width, cat_height, m):
                    return score
            for b in bird_list:
                if check_collision(cat_x, cat_y, cat_width, cat_height, b):
                    return score

        screen.fill(SKY_COLOR)
        draw_ground()
        for cl in cloud_list:
            screen.blit(cl[4], (cl[0], cl[1]))
        if game_start:
            screen.blit(cat_pic, (cat_x, cat_y))
            for m in mushroom_list:
                screen.blit(m[4], (m[0], m[1]))
            for b in bird_list:
                screen.blit(b[4], (b[0], b[1]))
            show_score(score)
            score += 1
            if score % 600 == 0:
                obstacle_speed += 0.8
        else:
            show_tip()

        pygame.display.update()
        clock.tick(60)

def game_over_screen(final_score):
    while True:
        screen.fill(SKY_COLOR)
        pygame.draw.rect(screen, GROUND_COLOR, [0, 350, WIDTH, 50])
        font_big = get_chinese_font(50)
        over_text = font_big.render("游戏结束！", True, (120, 72, 32))
        score_text = font_big.render("最终得分：" + str(final_score), True, BLACK)
        tip_text = font_big.render("R 重新开始 | Q 退出", True, BLACK)

        screen.blit(over_text, (200, 60))
        screen.blit(score_text, (160, 130))
        screen.blit(tip_text, (130, 200))

        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

def main():
    while True:
        final_score = run_game()
        restart = game_over_screen(final_score)
        if not restart:
            break

if __name__ == "__main__":
    main()
