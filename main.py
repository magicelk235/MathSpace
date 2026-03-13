#Magicelk235™ copyright 2024© All rights reserved
import pygame
import random
import time
from sys import exit
from sympy import symbols, Eq, solve, sympify

def is_number(number):
    try:
        # try to make the input float
        float(number)
        # return true if he made the input float
        return True
    # check to see if there are any errors and if so he returns false
    except:
        return False

def generate_math_problem():
    x = symbols('x')
    inequality = ""
    problem = ""
    # Define the inequality
    solution = "1/1"
    while "/" in solution or "True" in solution or "False" in solution or ("0" in solution and len(solution) == 3):
        solution = "1/1"


        a = random.randint(2, 10)
        b = random.randint(2, 10)
        c = random.randint(2, 5)
        d = random.randint(2, 10)
        e = random.randint(2, 10)
        f = random.randint(2, 5)
        g = random.randint(2, 10)
        h = random.randint(2, 10)
        i = random.randint(2, 5)
        j = random.randint(2, 10)
        k = random.randint(2, 10)
        l = random.randint(2, 5)
        action_math = ["+","-","*","/"]
        symbols_math = [">","<",">=",">="]
        symbols_visual = [">", "<", "≥", "≤"]

        random1 = random.randint(0,1)
        random2 = random.randint(0,1)
        random3 = random.randint(0,1)
        random4 = random.randint(0,3)
        random5 = random.randint(0,1)
        random6 = random.randint(0,1)
        random7 = random.randint(0,1)

        inequality = sympify(f"({a} * {x} {action_math[random1]} {b})/({c}) {action_math[random2]} ({d} * {x} {action_math[random3]} {e})/({f}) {symbols_math[random4]} ({g} * {x} {action_math[random5]} {h})/({i}) {action_math[random6]} ({j} * {x} {action_math[random7]} {k})/({l})")
        problem = f"({a}x{action_math[random1]}{b})/({c}){action_math[random2]}({d}x{action_math[random3]}{e})/({f}){symbols_visual[random4]}({g}x{action_math[random5]}{h})/({i}){action_math[random6]}({j}x{action_math[random7]}{k})/({l})"



        while True:
            try:
                raw_solution = solve(inequality, x)
                if raw_solution != True and raw_solution != False:
                    break
                else:
                    raise ValueError('error')
            except:
                a = random.randint(2, 10)
                b = random.randint(2, 10)
                c = random.randint(2, 5)
                d = random.randint(2, 10)
                e = random.randint(2, 10)
                f = random.randint(2, 5)
                g = random.randint(2, 10)
                h = random.randint(2, 10)
                i = random.randint(2, 5)
                j = random.randint(2, 10)
                k = random.randint(2, 10)
                l = random.randint(2, 5)
                inequality = sympify(
                    f"({a} * {x} {action_math[random1]} {b})/({c}) {action_math[random2]} ({d} * {x} {action_math[random3]} {e})/({f}) {symbols_math[random4]} ({g} * {x} {action_math[random5]} {h})/({i}) {action_math[random6]} ({j} * {x} {action_math[random7]} {k})/({l})")
                problem = f"({a}x{action_math[random1]}{b})/({c}){action_math[random2]}({d}x{action_math[random3]}{e})/({f}){symbols_visual[random4]}({g}x{action_math[random5]}{h})/({i}){action_math[random6]}({j}x{action_math[random7]}{k})/({l})"
        solution = str(raw_solution)
        if solution.replace("(-oo < x)", "") != False:
            solution = solution.replace("(-oo < x)", "")
        if solution.replace("(oo < x)", "") != False:
            solution = solution.replace("(oo < x)", "")
        if solution.replace("(-oo > x)", "") != False:
            solution = solution.replace("(-oo > x)", "")
        if solution.replace("(oo > x)", "") != False:
            solution = solution.replace("(oo > x)", "")

        if solution.replace("(x < -oo)", "") != False:
            solution = solution.replace("(x < -oo)", "")
        if solution.replace("(x < oo)", "") != False:
            solution = solution.replace("(x < oo)", "")
        if solution.replace("(x > -oo)", "") != False:
            solution = solution.replace("(x > -oo)", "")
        if solution.replace("(x > oo)", "") != False:
            solution = solution.replace("(x > oo)", "")
        if solution.replace("<=", "≤") != False:
            solution = solution.replace("<=", "≤")
        if solution.replace(">=", "≥") != False:
            solution = solution.replace(">=", "≥")
        solution = solution.replace("&", "")
        solution = solution.replace("(", "")
        solution = solution.replace(")", "")
        solution = solution.replace(" ", "")
        solution = solution.strip()

    returner = [problem,solution]
    return returner  # Return the problem and the solution


class oil:
    def __init__(self):
        self.x = random.randint(0, 760)
        self.y = -20
        self.oil_ser = pygame.image.load('assets/oil.png')
        self.oil_rec = self.oil_ser.get_rect(topleft=(self.x, self.y))
        self.moving = True
    def move(self):
        if self.y < 420:
            self.moving = True
            self.y += 1
            self.oil_ser = pygame.image.load('assets/oil.png')
            self.oil_rec = self.oil_ser.get_rect(topleft=(self.x, self.y))
            screen.blit(self.oil_ser, self.oil_rec)
        else:
            self.x = random.randint(0, 760)
            self.y = -20
            self.moving = False
class laser:

    def __init__(self,speed,x,y):
        self.spaceship_x = x
        self.spaceship_y = y
        self.y = self.spaceship_y
        self.x = self.spaceship_x
        self.laser_speed = speed
        self.laser_ser = pygame.image.load('assets/spaceship_laser.png')
        self.laser_rec = self.laser_ser.get_rect(topleft=(self.x, self.y))
        self.move = False

    def moves(self):
        if self.y > -20:
            self.move = True
            self.y -= self.laser_speed
            self.laser_rec = self.laser_ser.get_rect(topleft=(self.x, self.y))
            screen.blit(self.laser_ser, self.laser_rec)
        else:
            self.x = 2598
            self.y = 2195
            self.laser_rec = self.laser_ser.get_rect(topleft=(self.x, self.y))
            screen.blit(self.laser_ser, self.laser_rec)
            self.move = False


class sprite:
    def __init__(self, x, y, speed):
        import pygame
        self.hit_tine = 0
        self.x = x
        self.y = y
        self.speed = speed
        self.spaceship_ser = pygame.image.load('assets/spaceship_stay.png')
        self.spaceship_rec = self.spaceship_ser.get_rect(topleft=(self.x,self.y))
        self.hearts = 10
        self.laser = laser(5,-2315,-6136)
        self.fuel = 30.0
        self.restart = True
        self.score = 0
        self.fuel_can = oil()
        self.oil_clock = 0
        self.oil_restart = True
        self.total_time = 0
        self.speed_oil = 0
        self.seconds = 0
        pygame.time.set_timer(pygame.USEREVENT, 1000)

    def move(self):
        if self.hearts > 0:
            text = pygame.font.Font(None, 20)
            score_text_ser = text.render(f"Score: {self.score}", True, 'goldenrod1')
            heart_text_ser = text.render(f"Heart: {self.hearts}", True, 'red4')
            fuel_text_ser = text.render(f"Fuel: {int(self.fuel)}", True, 'saddlebrown')
            pygame.time.Clock()
            screen.blit(score_text_ser, (0, 0))
            screen.blit(heart_text_ser, (0, 20))
            screen.blit(fuel_text_ser, (0, 40))
            for e in pygame.event.get():
                if e.type == pygame.USEREVENT:
                    self.oil_clock += 1
                    self.total_time += 1
                    self.seconds += 1
            if self.oil_restart:
                self.oil_clock = 0
                pygame.time.set_timer(pygame.USEREVENT, 1000)
                self.oil_restart = False
            if self.oil_clock >= 15:
                if self.fuel_can.moving:
                    self.fuel_can.move()
                else:
                    self.fuel_can.moving = True
                    self.oil_restart = True

            if self.spaceship_rec.colliderect(self.fuel_can.oil_rec):
                self.fuel_can.y = 2304
                self.fuel_can.oil_rec = self.fuel_can.oil_ser.get_rect(topleft=(self.fuel_can.x, self.fuel_can.y))
                self.fuel += 10
            keys = pygame.key.get_pressed()

            if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.x < 800 - 90:
                self.x += self.speed
                self.spaceship_rec = self.spaceship_ser.get_rect(topleft=(self.x, self.y))
            if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.x > 0:
                self.x -= self.speed
                self.spaceship_rec = self.spaceship_ser.get_rect(topleft=(self.x, self.y))
            if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.y < 400 - 92:
                self.y += self.speed
                self.spaceship_rec = self.spaceship_ser.get_rect(topleft=(self.x, self.y))
            if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.y > 0:
                self.y -= self.speed
                self.spaceship_rec = self.spaceship_ser.get_rect(topleft=(self.x, self.y))
            if keys[pygame.K_SPACE]:
                if not self.laser.move and self.fuel >= 2:
                    self.laser.x = self.x
                    self.laser.y = self.y
                    self.laser.move = True
                    self.fuel -= 0.5
            if self.laser.move:
                self.laser.moves()


            if keys[pygame.K_LSHIFT] and self.fuel > 0 or keys[pygame.K_RSHIFT] and self.fuel > 0:
                self.speed = 4
                self.spaceship_ser = pygame.image.load('assets/spaceship_move.png')
                screen.blit(self.spaceship_ser, (self.x, self.y))
                self.fuel -= 0.01
            else:
                self.speed = 2
                self.spaceship_ser = pygame.image.load('assets/spaceship_stay.png')
                screen.blit(self.spaceship_ser, self.spaceship_rec)
        return self.seconds

class meteor:
    def __init__(self, speed,x,y):
        self.x = x
        self.y = y
        self.speed = speed
        self.meteor_ser = pygame.image.load('assets/meteor.png')
        self.meteor_rec = self.meteor_ser.get_rect(topleft=(self.x,self.y))

    def move(self):
        screen.blit(self.meteor_ser, self.meteor_rec)
        if self.y < 420:
            self.y += self.speed
            self.meteor_rec = self.meteor_ser.get_rect(topleft=(self.x, self.y))
            screen.blit(self.meteor_ser, self.meteor_rec)
        else:
            self.y = -20
            self.speed = random.randint(1, 3)
            self.x = random.randint(0, 760)

def collide(sprite, meteor):
    colliding = False
    if sprite.laser.laser_rec.colliderect(meteor.meteor_rec):
        meteor.y = 620
        meteor.x = 1000
        meteor.meteor_rec = meteor.meteor_ser.get_rect(topleft=(meteor.x, meteor.y))
        sprite.hit_tine += 1
        if sprite.hit_tine >= 3:
            sprite.hit_tine -= 3
            return False
    elif sprite.spaceship_rec.colliderect(meteor.meteor_rec) and not colliding:
        meteor.y = 620
        meteor.x = 1000
        sprite.spaceship_ser = pygame.image.load('assets/spaceship_stay.png')
        sprite.spaceship_rec = sprite.spaceship_ser.get_rect(topleft=(sprite.x, sprite.y))
        meteor.meteor_rec = meteor.meteor_ser.get_rect(topleft=(meteor.x,meteor.y))
        sprite.hearts -= 1
    return True


meteor1 = meteor(2,0,random.randint(0, 760))
meteor2 = meteor(2,0,random.randint(0, 760))
meteor3 = meteor(2,0,random.randint(0, 760))
meteor4 = meteor(2,0,random.randint(0, 760))
meteor5 = meteor(2,0,random.randint(0, 760))
background = pygame.image.load('assets/background.png')
main_menu = pygame.image.load('assets/main_menu1.png')
info_menu = pygame.image.load('assets/main_menu2.png')
info_text = pygame.image.load('assets/info.png')
pygame.init()
seconds = 0
total_time = 900
minutes = 15
screen = pygame.display.set_mode((800,400),pygame.SCALED | pygame.RESIZABLE)
player_1_score = -1
moving = True
hack = False
extra_time = 0
pygame.time.set_timer(pygame.USEREVENT, 1000)
spaceship = sprite(100,400 - 92,1)
second_text = pygame.font.Font(None, 20)
text = pygame.font.Font('assets/font.otf', 12)
big_text = pygame.font.Font('assets/font.otf', 24)
bigger_text = pygame.font.Font('assets/font.otf', 36)
game_name_text_ser = bigger_text.render(f"-=Spacemath=-", True, 'white')
icon = pygame.image.load('assets/spaceship_stay.png')
game_started = False
info_menu_now = False
pygame.display.set_caption("Spacemath")
pygame.display.set_icon(icon)
while True:

    if game_started:
        screen.fill((0, 0, 0))
        screen.blit(background, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.USEREVENT:
                seconds -= 1
                total_time -= 1
        if moving:
            if seconds > 9:
                time_text_ser = second_text.render(f"{minutes}:{seconds}", False, 'Gray')
            else:
                time_text_ser = second_text.render(f"{minutes}:0{seconds}", False, 'Gray')
            screen.blit(time_text_ser, (765, 0))
            times = spaceship.move()
            seconds -= times
            total_time -= times
            spaceship.seconds = 0
            if seconds < 0:
                seconds += 60
                minutes -= 1
            meteor1.move()
            meteor2.move()
            meteor3.move()
            meteor4.move()
            meteor5.move()
            if total_time <= 897 or hack:
                moving = collide(spaceship, meteor1)
                if moving:
                    moving = collide(spaceship, meteor2)
                if moving:
                    moving = collide(spaceship, meteor3)
                if moving:
                    moving = collide(spaceship, meteor4)
                if moving:
                    moving = collide(spaceship, meteor5)
        else:
            problem_and_answer = generate_math_problem()
            problem = problem_and_answer[0]
            raw_problem = problem_and_answer[0]
            answer = problem_and_answer[1]
            answer = answer.replace(" ", "")
            symbols_visual = [">", "<", "≥", "≤"]
            top_text = ""
            bottom_text = ""
            top_problem = ""
            bottom_problem = ""
            c = 0
            for i in answer:
                c += 1
                if i == "x":
                    if c >= 3:
                        if ">" in answer or "<" in answer:
                            if len(answer) == 3:
                                answer = f"{answer[2]}>{answer[0]}"
                            elif len(answer) == 4:
                                answer = f"{answer[3]}>{answer[0]}{answer[1]}"
                            elif len(answer) == 5:
                                answer = f"{answer[4]}>{answer[0]}{answer[1]}{answer[2]}"
                            elif len(answer) == 6:
                                answer = f"{answer[5]}>{answer[0]}{answer[1]}{answer[2]}{answer[3]}"
                            elif len(answer) == 7:
                                answer = f"{answer[6]}>{answer[0]}{answer[1]}{answer[2]}{answer[3]}{answer[4]}"
                            elif len(answer) == 8:
                                answer = f"{answer[7]}>{answer[0]}{answer[1]}{answer[2]}{answer[3]}{answer[4]}{answer[5]}"
                            else:
                                answer = f"{answer[2]}>{answer[0]}"
                        else:
                            if len(answer) == 3:
                                answer = f"{answer[2]}≥{answer[0]}"
                            elif len(answer) == 4:
                                answer = f"{answer[3]}≥{answer[0]}{answer[1]}"
                            elif len(answer) == 5:
                                answer = f"{answer[4]}≥{answer[0]}{answer[1]}{answer[2]}"
                            elif len(answer) == 6:
                                answer = f"{answer[5]}≥{answer[0]}{answer[1]}{answer[2]}{answer[3]}"
                            elif len(answer) == 7:
                                answer = f"{answer[6]}≥{answer[0]}{answer[1]}{answer[2]}{answer[3]}{answer[4]}"
                            elif len(answer) == 8:
                                answer = f"{answer[7]}≥{answer[0]}{answer[1]}{answer[2]}{answer[3]}{answer[4]}{answer[5]}"
                            else:
                                answer = f"{answer[2]}≥{answer[0]}"

            solve_time = 0

            breaking = False
            input_text = ""
            while True:
                screen.fill((0, 0, 0))
                screen.blit(background, (0, 0))
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()
                    if event.type == pygame.KEYDOWN:
                        if event.unicode == "1":
                            input_text = f"{input_text}1"
                        if event.unicode == "2":
                            input_text = f"{input_text}2"
                        if event.unicode == "3":
                            input_text = f"{input_text}3"
                        if event.unicode == "4":
                            input_text = f"{input_text}4"
                        if event.unicode == "5":
                            input_text = f"{input_text}5"
                        if event.unicode == "6":
                            input_text = f"{input_text}6"
                        if event.unicode == "7":
                            input_text = f"{input_text}7"
                        if event.unicode == "8":
                            input_text = f"{input_text}8"
                        if event.unicode == "9":
                            input_text = f"{input_text}9"
                        if event.unicode == "0":
                            input_text = f"{input_text}0"
                        if event.unicode == "-":
                            input_text = f"{input_text}-"
                        if event.unicode == "x":
                            input_text = f"{input_text}x"
                        if event.unicode == "+":
                            input_text = f"{input_text}+"
                        if event.unicode == "*":
                            input_text = f"{input_text}*"
                        if event.unicode == "/":
                            input_text = f"{input_text}/"
                        if event.unicode == "=":
                            input_text = f"{input_text}="
                        if event.unicode == "?":
                            input_text = f"{input_text}?"
                        if event.unicode == ">":
                            input_text = f"{input_text}>"
                        if event.unicode == ":":
                            input_text = f"{input_text}:"
                        if event.unicode == "r":
                            input_text = f"{input_text}r"
                        if event.unicode == "<":
                            input_text = f"{input_text}<"
                        if event.unicode == "(":
                            input_text = f"{input_text}("
                        if event.unicode == ")":
                            input_text = f"{input_text})"
                        if event.unicode == "\\":
                            input_text = f"{input_text}\\"
                        if event.unicode == ".":
                            input_text = f"{input_text}."
                        if event.key == pygame.K_RETURN:
                            if input_text != "":
                                if len(input_text) > 1:
                                    if input_text[0] == "x" and input_text[1] in symbols_visual:
                                        breaking = True

                                    elif "\\r" in input_text:
                                        problem = raw_problem
                                        top_problem = ""
                                        bottom_problem = ""
                                        bottom_text = ""
                                        top_text = ""
                                        input_text = ""
                                    else:
                                        problem = input_text
                                        top_problem = top_text
                                        bottom_problem = bottom_text
                                        bottom_text = ""
                                        top_text = ""
                                        input_text = ""
                        if event.key == pygame.K_BACKSPACE:
                            if input_text[-1:] != "~":
                                input_text = input_text[:-1]
                            else:
                                top_len = len(top_text) - 1
                                bottom_len = len(bottom_text) - 1
                                text_len = len(input_text) - 1
                                top_num = ""
                                bottom_num = ""
                                while top_text[top_len] != " ":
                                    top_num = f"{top_text[top_len]}{top_num}"
                                    top_len -= 1
                                    top_text = top_text[:-1]
                                    if top_len == -1:
                                        top_len = 0
                                        break
                                while bottom_text[bottom_len] != " ":
                                    bottom_num = f"{bottom_text[bottom_len]}{bottom_num}"
                                    bottom_len -= 1
                                    bottom_text = bottom_text[:-1]
                                    if bottom_len == -1:
                                        bottom_len = 0
                                        break
                                if len(bottom_text) != 0:
                                    while bottom_text[bottom_len] == " ":
                                        bottom_len -= 1
                                        bottom_text = bottom_text[:-1]
                                        if bottom_len == -1:
                                            break
                                    while top_text[top_len] == " ":
                                        top_len -= 1
                                        top_text = top_text[:-1]
                                        if top_len == -1:
                                            break
                                while input_text[text_len] == "~":
                                    text_len -= 1
                                    input_text = input_text[:-1]
                                    if text_len == -1:
                                        break
                                input_text = f"{input_text}({top_num})/({bottom_num}"
                    if event.type == pygame.USEREVENT:
                        seconds -= 1
                        solve_time += 1

                if "\\" in input_text:
                    action_math = ["+", "/", "*", "-"]
                    number1 = ""
                    number2 = ""
                    action = ""
                    num1 = True
                    was_found = False
                    for i in input_text:
                        if was_found:
                            if i not in action_math:
                                if num1:
                                    number1 = f"{number1}{i}"
                                else:
                                    number2 = f"{number2}{i}"
                            else:
                                num1 = False
                                action = i
                        if "\\" == i:
                            was_found = True
                    if input_text[-1:] == "\\":
                        number2 = number2.replace("\\", "")
                        if is_number(number1) and is_number(number2):
                            try:
                                input_text = input_text.replace(f"\\{number1}{action}{number2}\\", "")
                                input_text = f"{input_text}{eval(f'{number1} {action} {number2}')}"
                            except:
                                pass

                if input_text.replace("<=", "≤") != False:
                    input_text = input_text.replace("<=", "≤")
                if input_text.replace(">=", "≥") != False:
                    input_text = input_text.replace(">=", "≥")
                if input_text.replace("=<", "≤") != False:
                    input_text = input_text.replace("=<", "≤")
                if input_text.replace("=>", "≥") != False:
                    input_text = input_text.replace("=>", "≥")
                problem_text_ser = big_text.render(f"{problem}", True, 'slategrey')
                if input_text == "\\\:1x<->0x?6x<->6x":
                    spaceship.hearts = 1000
                    spaceship.score = 100000
                    spaceship.fuel = 1000000000.0
                    seconds = 1000
                    hack = True
                    input_text = input_text.replace("\\\:1x<->0x?6x<->6x", "")
                if hack:
                    answer_ser = big_text.render(f"{answer}", True, 'slategrey')
                    screen.blit(answer_ser, (180, 280))
                if "/" in input_text and (")" and "(") in input_text:
                    k = -1
                    top_num = ""
                    bottom_num = ""
                    deviation_check = False
                    top_checked = False
                    bottom_checked = False
                    worked = False
                    for i in input_text:
                        k += 1
                        if "/" == i or deviation_check:
                            top = k - 1
                            bottom = k + 1
                            parenthesis_left = 0
                            parenthesis_right = 0
                            deviation_check = True
                            for n in input_text:
                                if n == "(":
                                    parenthesis_left += 1
                                if n == ")":
                                    parenthesis_right += 1
                            if parenthesis_left > 1 and parenthesis_right > 1:
                                try:
                                    if not bottom_checked and input_text[bottom] == "(":
                                        bottom += 1
                                        while input_text[bottom] != ")":
                                            bottom_num = f"{bottom_num}{input_text[bottom]}"
                                            if bottom != len(input_text):
                                                bottom += 1
                                        bottom_checked = True

                                    if not top_checked and input_text[top] == ")":
                                        top -= 1
                                        while input_text[top] != "(":
                                            top_num = f"{input_text[top]}{top_num}"
                                            if bottom != 1:
                                                top -= 1
                                        top_checked = True
                                except:
                                    pass
                                if top_num != "" and bottom_num != "":
                                    if len(top_num) >= len(bottom_num):
                                        input_text = input_text.replace(f"({top_num})/({bottom_num})",
                                                                        "~" * len(top_num))
                                    if len(top_num) <= len(bottom_num):
                                        input_text = input_text.replace(f"({top_num})/({bottom_num})",
                                                                        "~" * len(bottom_num))
                                    if top - 1 != -1 and not worked:

                                        if " " not in top_text and " " not in bottom_text:
                                            top_num = (" " * (top - len(top_text))) + top_num
                                            bottom_num = (" " * (top - len(bottom_text))) + bottom_num
                                            worked = True
                                        else:
                                            top_num = (" " * (top - len(top_text))) + top_num
                                            bottom_num = (" " * (top - len(bottom_text))) + bottom_num
                                            worked = True
                                        bottom_text = bottom_text + bottom_num
                                        top_text = top_text + top_num
                                        top_num = ""
                                        bottom_num = ""
                                    elif not worked:
                                        bottom_text = bottom_text + bottom_num
                                        top_text = top_text + top_num
                                        top_num = ""
                                        bottom_num = ""
                                        worked = True


                if "/" in problem and (")" and "(") in problem:
                    k = -1
                    top_num = ""
                    bottom_num = ""
                    deviation_check = False
                    top_checked = False
                    bottom_checked = False
                    worked = False
                    for i in problem:
                        k += 1
                        if "/" == i or deviation_check:
                            top = k - 1
                            bottom = k + 1
                            parenthesis_left = 0
                            parenthesis_right = 0
                            deviation_check = True
                            for n in problem:
                                if n == "(":
                                    parenthesis_left += 1
                                if n == ")":
                                    parenthesis_right += 1
                            if parenthesis_left > 1 and parenthesis_right > 1:
                                if not bottom_checked and problem[bottom] == "(":
                                    bottom += 1
                                    while problem[bottom] != ")":
                                        bottom_num = f"{bottom_num}{problem[bottom]}"
                                        if bottom != len(problem):
                                            bottom += 1
                                    bottom_checked = True
                                if not top_checked and problem[top] == ")":
                                    top -= 1
                                    while problem[top] != "(":
                                        top_num = f"{problem[top]}{top_num}"
                                        if bottom != 1:
                                            top -= 1
                                    top_checked = True

                            if top_num != "" and bottom_num != "":
                                if len(top_num) >= len(bottom_num):
                                    problem = problem.replace(f"({top_num})/({bottom_num})", "~" * len(top_num))
                                if len(top_num) <= len(bottom_num):
                                    problem = problem.replace(f"({top_num})/({bottom_num})", "~" * len(bottom_num))
                                if top - 1 != -1 and not worked:

                                    if " " not in top_problem and " " not in bottom_problem:
                                        top_num = (" " * (top - len(top_problem))) + top_num
                                        bottom_num = (" " * (top - len(bottom_problem))) + bottom_num
                                    else:
                                        top_num = (" " * (top - len(top_problem))) + top_num
                                        bottom_num = (" " * (top - len(bottom_problem))) + bottom_num
                                    bottom_problem = bottom_problem + bottom_num
                                    top_problem = top_problem + top_num
                                    top_num = ""
                                    bottom_num = ""
                                    worked = True
                                elif not worked:
                                    bottom_problem = bottom_problem + bottom_num
                                    top_problem = top_problem + top_num
                                    top_num = ""
                                    bottom_num = ""
                                    worked = True

                if total_time <= 0:
                    breaking = True
                if seconds < 0:
                    seconds += 60
                    minutes -= 1
                input_text_ser = big_text.render(f"{input_text}", True, 'slategrey')
                bottom_text_ser = big_text.render(f"{bottom_text}", True, 'slategrey')
                top_text_ser = big_text.render(f"{top_text}", True, 'slategrey')
                bottom_problem_ser = big_text.render(f"{bottom_problem}", True, 'slategrey')
                top_problem_ser = big_text.render(f"{top_problem}", True, 'slategrey')


                screen.blit(input_text_ser, (140, 250))
                screen.blit(bottom_text_ser, (140, 270))
                screen.blit(top_text_ser, (140, 230))
                screen.blit(problem_text_ser, (140, 170))
                screen.blit(bottom_problem_ser, (140, 190))
                screen.blit(top_problem_ser, (140, 150))

                if seconds > 9:
                    time_text_ser = second_text.render(f"{minutes}:{seconds}", False, 'Gray')
                else:
                    time_text_ser = second_text.render(f"{minutes}:0{seconds}", False, 'Gray')
                screen.blit(time_text_ser, (765, 0))
                pygame.display.update()
                if breaking:
                    if answer == input_text:
                        if solve_time < 40:
                            spaceship.score += 8
                        elif solve_time < 60:
                            spaceship.score += 6
                        elif solve_time < 90:
                            spaceship.score += 4
                        else:
                            spaceship.score += 2
                    else:
                        answer_ser = big_text.render(f"{answer}", True, 'slategrey')
                        screen.blit(answer_ser, (140, 280))
                        pygame.display.update()
                        seconds += 1
                        total_time += 1
                        time.sleep(1.0)
                    moving = True
                    break
        if (total_time <= 0 or spaceship.hearts <= 0) and player_1_score == -1:
            screen.fill((0, 0, 0))
            screen.blit(background, (0, 0))
            player_1_score = spaceship.score
            spaceship = sprite(100, 400 - 92, 1)
            end_text_ser = big_text.render("Player 1 Game Over", True, 'Red')
            screen.blit(end_text_ser, (200, 180))
            pygame.display.flip()
            time.sleep(5)
            total_time = 905
            minutes = 15
            seconds = 5
            if seconds > 9:
                time_text_ser = text.render(f"{minutes}:{seconds}", False, 'Gray')
            else:
                time_text_ser = text.render(f"{minutes}:0{seconds}", False, 'Gray')



        if player_1_score != -1 and (total_time <= 0 or spaceship.hearts <= 0):
            if player_1_score > spaceship.score:
                end_text_ser = big_text.render("Player 1 Won", True, 'Gold')
            elif player_1_score < spaceship.score:
                end_text_ser = big_text.render("Player 2 Won", True, 'Gold')
            else:
                end_text_ser = big_text.render("It's a Tie", True, 'Gold')
            screen.blit(end_text_ser, (300, 190))
            spaceship.spaceship_rec = spaceship.spaceship_ser.get_rect(topleft=(124214, 124214))

    else:
        screen.fill((0, 0, 0))
        if info_menu_now:
            screen.blit(info_menu, (0, 0))
            screen.blit(info_text, (200, 0))
        else:
            screen.blit(main_menu, (0, 0))
            screen.blit(game_name_text_ser, (255, 50))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.unicode == "i":
                    info_menu_now = True
                elif event.unicode == "b":
                    info_menu_now = False
                elif event.key == pygame.K_RETURN:
                    game_started = True
    pygame.display.update()