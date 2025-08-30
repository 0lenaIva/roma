import pygame
import random
pygame.init()
SIZE = (700, 400)
Answer_color = (150,150,150)
Answer_color_2 = (250,150,150)

class Question:
    def __init__(self,question, answer1, correct, answer2, answer3):
        self.question = Area(0,0,SIZE[0],150,question,None,(255,255,255),35)
        self.correct = correct
        answers = [
            answer1, 
            self.correct,
            answer2,
            answer3
        ]
        random.shuffle(answers)
        self.answers = []
        w = SIZE[0]// 2  - 25
        h = SIZE[1]// 4 - 15 
        x,y = (SIZE[0] - w*2) / 4, 200
        count = 0
        for i in range(2):
            for j in range(2):
                self.answers.append(Area(x,y,w,h,answers[count],Answer_color,(255,255,255)))
                x+= w + (SIZE[0] - w*2) / 2
                count+=1
            x=(SIZE[0] - w*2) / 4
            y+=h + 15
    def reset(self):
        self.question.reset()
        for q in self.answers:
            q.fill()
            q.reset()

class Area:
    def __init__(self,x,y,w,h,text,color,color_text,size = 25):
        self.rect = pygame.Rect(x,y,w,h)
        self.text = pygame.font.SysFont('Monospace', size).render(text,True,color_text)
        self.color = color
        self.t = text
    def fill(self):
        pygame.draw.rect(main_window,self.color, self.rect)
    def reset(self):
        main_window.blit(self.text, (self.rect.centerx - self.text.get_width()//2, self.rect.centery - self.text.get_height()//2))
    def change_color(self,color):
        self.color = color

main_window = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

q = [
    Question('2+2=','5','4','-4.0','22'),
    Question('2+3=','7','5','4.5','23'),
]

tempalate = 0


running = True
while running:
    main_window.fill((0,50,35))
    q[tempalate].reset()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
                x,y = event.pos
                for a in q[tempalate].answers:
                    if a.rect.collidepoint(x,y):
                        if q[tempalate].correct == a.t:
                            print('+')
                        else:
                            print('-')
                        tempalate += 1
        if  event.type == pygame.MOUSEMOTION:
                x,y = event.pos
                for a in q[tempalate].answers:
                    if a.rect.collidepoint(x,y):
                        a.change_color(Answer_color_2)
                    else:
                        a.change_color(Answer_color)

    pygame.display.update()
    clock.tick(60)
