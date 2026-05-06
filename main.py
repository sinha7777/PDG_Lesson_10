import pgzrun

TITLE = "QUIZ_GAME"
HEIGHT = 650
WIDTH = 870

marquee_box = Rect(0,0,880,80)
question_box = Rect(0,0,650,150)
timer_box = Rect(0,0,150,150)
skip_box = Rect(0,0,150,330)
answer_box1 = Rect(0,0,300,150)
answer_box2 = Rect(0,0,300,150)
answer_box3 = Rect(0,0,300,150)
answer_box4 = Rect(0,0,300,150)

#Move the boxes
marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
timer_box.move_ip(700,100)
skip_box.move_ip(700,270)

answer_box1.move_ip(20,270)
answer_box2.move_ip(370,270)
answer_box3.move_ip(20,450)
answer_box4.move_ip(370,450)

# varibles
score = 0
time_left = 10
is_game_over = False
question_file_name = "questions.txt"
marquee_message = ""
answer_boxes = [answer_box1,answer_box2,answer_box3,answer_box4]
questions = []
question_count = 0
question_index = 0

#draw
def draw():
    global marquee_message
    screen.clear()
    screen.fill("black")

    screen.draw.filled_rect(marquee_box,"black")
    screen.draw.filled_rect(question_box,"light pink")
    screen.draw.filled_rect(timer_box,"light green")
    screen.draw.filled_rect(skip_box,"light blue")

    for answer_box in answer_boxes:
        screen.draw.filled_rect(answer_box,"orange")
    
    marquee_message = "Welcome to quiz master.."+f"Q: {question_index} of {question_count}"
    screen.draw.textbox(marquee_message,marquee_box,color = "white")

    screen.draw.textbox(str(time_left),timer_box,color = "white")
    screen.draw.textbox("skip",skip_box,color = "white")
    screen.draw.textbox(question[0].strip(),question_box,color = "black")
    index = 1
    for answer_box in answer_boxes:
        screen.draw.textbox(question[index].strip(),answer_box,color = "black")
        index += 1

def move_maquee():
    marquee_box.x = marquee_box.x - 3
    if marquee_box.right < 0:
        marquee_box.left = WIDTH

def update():
    move_maquee()

def read_question_file():
    global question_count,questions
    q_file=open(question_file_name,"r")
    for question in q_file:
        questions.append(question)
        question_count += 1
    q_file.close()

def read_next_question():
    global question_index
    question_index += 1
    return questions.pop(0).split("|")

read_question_file()
question = read_next_question()
#question = ["Question....","ans1","ans2","ans3","ans4","1"]
pgzrun.go()