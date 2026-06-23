# import libraries
import time
import random

#variables
player_name = ""
get_userdata = ""
question = 0
Total_score = 0    
score = 0
options = ["a", "b", "c", "d"]
prompt = "choose a, b, c or d: "


# functions
def valid_input(prompt, options):
    answer = input(prompt).lower()
    while answer not in options:
        print("please enter a valid input")
        answer = input(prompt)
    return answer 


def print_pause(message_to_print):
    print(message_to_print)
    time.sleep(2)

def corect(total_score,score):
        print_pause("Correct answer")
        score = 5
        total_score += score
        print_pause("you got "+str(score)+" points")
        print_pause(player_name+",your total score is: "+str(total_score)+" points")
        return total_score , score   
        
def wrong(total_score,score):
        print_pause("Wrong answer")
        score = -2
        total_score += score
        print_pause("you got "+str(score)+" points")
        print_pause(player_name+",your total score is: "+str(total_score)+" points")
        return total_score , score


  
# dictionary for questions of science , sprots and general information 
question_dict_science = { "1":"""What is the boiling temperature of water?
             \n  A-10    B-100    C-1000    D-10000 """,
            "2":"""Which is the most abundant element in the universe?
             \n A-Hydrogen    B-Helium    C-Oxygen    D-Nitrogen""",
            "3":"""What is the hardest substance available on earth?
            \n A-Iron    B-Diamond    C-Platinum    D-Gold""",
            "4":"""What is the unit of measurement of distance between Stars?
             \n A-Light Year    B-Coulomb    C-Ohm    D-Ampere""",
            "5": """What forces maintain the planets orbiting the sun?
            \n A-Gravitational    B-Electromagnetic    C-Strong    D-Weak""",
            "6":"""What is the name of the galaxy we live in?
             \n A-Black Eye    B-Andromeda    C-Tadpole    D-Milky Way""",
            "7":"""What is the name of the force holding us to the Earth?
             \n A-Strong    B-Electromagnetic    C-Gravity    D-Weak""",
            "8":"""What is the solar systems biggest star?
            \n A-Sirius    B-Sun    C-Polaris    D-Alpha Centauri""",
            "9":"""What is the name of the first satellite sent into space?
            \n A-Sputnik    B-Explorer    C-Vanguard    D-Discoverer""",
            "10":"""What is the name of the first manned spacecraft
              to reach the moon?
             \n A-Apollo 8    B-Apollo 9    C-Apollo 10    D-Apollo 11""",
            "11":"""Which blood type is referred to as the universal 
            donor?\n A-O    B-A    C-B    D-AB""",
            "12":"""What is the largest organ of the human body?
             \n A-Heart    B-Liver    C-Skin    D-Brain""",
            "13":"""What is the name of the tube that connects the 
            kidney to the bladder?
             \n A-Urethra    B-Ureter    C-Intestine    D-Pharynx""",
            "14":"""What is the total number of elements in the periodic
             table?\n A-118    B-119    C-120    D-121""",
            "15":"""What do bees collect and used to produce honey?
             \n A-Pollen    B-Nectar    C-Flower    D-Seed""",
            "16":"""What is the name of the largest part of the human 
            brain? \n A-Cerebrum    B-Cerebellum    C-Brainstem   
              D-Medulla""",
            "17":"""Which common substance has a chemical formula of NaCI?
             \n A-Bleach    B-Sugar    C-Baking Soda    D-salt""",
            "18":"""The chemical symbol, Au, is assigned to what element?
             \n A-Gold    B-Silver    C-Aluminum    D-Iron""",
            "19":"""What is the unit that is used to measure food energy?
             \n A-Calorie    B-Kilogram    C-Watt    D-Volt""",
            "20":"""What material can move through electricity and heat?
             \n A-Transistor    B-Insulator    C-Conductor    D-Resistor""",
            "21":"""Which metal is known as the best conductor of electricity?
             \n A-Copper    B-Silver    C-Gold    D-Aluminum"""}

question_dict_sports = {"1":"""What African country was the first
 ever to qualify for a World Cup?
            \n A-Gana    B-Nigeria    C-Egypt    D-Ethiopia""",
            "2":"""What is the record for red cards given in a 
            single soccer game?
            \n A-10    B-16    C-30    D-36""",
            "3":"""Who was the first British player to win league titles 
            in four countries?
            \n A-Zlatan Ibrahimovic    B-David Beckham    C-Harry Kane   
              D-James Milner""",
            "4":"""What is the only country to have played in every single 
            soccer World Cup?
            \n A-Brazil    B-Germany    C-Argentina    D-France""",
            "5":"""Who is the greatest soccer player, also known as 
            “The King of Soccer”?
            \n A-ronaldo    B-messi    C-Pelé    D-Diego Maradona""",
            "6":"""Which player scored the “Hand of God” goal in a match of 
            the 1986 World Cup?
            \n A-Pelé    B-Romário    C-Ronaldinho    D-Diego Maradona""",
            "7":"""Which country won the most FIFA World Cup titles?
            \n A-Germany    B-Brazil    C-Argentina    D-France""",
            "8":"""Which soccer player is nicknamed Zizou?
            \n A-Zinedine Zidane    B-Pelé    C-Ronaldinho   
              D-Diego Maradona""",
            "9":"""Which former German soccer player was called “Der Kaiser”?
            \n A-Oliver Kahn    B-Gerd Müller    C-Franz Beckenbauer    
            D-Lothar Matthäus""",
            "10":"""Anfield is the home stadium of which English soccer club?
            \n A-Manchester City    B-Arsenal    C-Chelsea    D-Liverpool""",
            "11":"""How long could a goalkeeper hold on the ball?
            \n A-5 seconds    B-6 seconds    C-7 seconds    D-8 seconds""",
            "12":"""Which soccer player is considered the greatest
              goalkeeper of all time?
            \n A-Lev Yashin    B-Peter Schmeichel    C-Oliver Kahn   
              D-Gianluigi Buffon""",
            "13":"""How many countries competed in the first FIFA World
              Cup in 1930?
            \n A-11    B-12    C-13    D-14""",
            "14":"""UEFA Champions League is one of the most prestigious club
              tournaments in the world. Which of the following club 
              won the most titles?
            \n A-AC Milan    B-Liverpool    C-Bayern Munich    
            D-Real Madrid""",
            "15":"""What country was the World Cup held for the first time?
            \n A-Brazil    B-Uruguay    C-Russia    D-Italy""",
            "16":"""How many World Cup titles did Brazil win?
            \n A-5    B-6    C-7    D-4""",
            "17":"""Who won the Ballon d'Or in 2015?
            \n A-messi    B-Luka Modrić    C-Cristiano Ronaldo   
              D-Karim Benzema""",
            "18":"""Which team was able to win the first World Cup 
            twice in a row?
            \n A-Brazil    B-Germany    C-Argentina    D-Italy""",
            "19":"""Who is the first to win the World Cup?
            \n A-Brazil    B-Uruguay    C-Russia    D-Italy""",
            "20":"""What is the first Arab country has participated in
              the World Cup?
            \n A-Algeria    B-Morocco    C-Egypt    D-Tunisia""",
            "21":"""How many current basketball players does each team have?
            \n A-7    B-6    C-5    D-4"""}

question_dict_general_information = {"1":"""What is the capital of India?
            \n A-New Delhi    B-Mumbai    C-Kolkata    D-Chennai""",
            "2":"""What is the capital of Australia?
            \n A-Sydney    B-Canberra    C-Perth    D-Melbourne""",
            "3":"""Where is the shrine of Abraham, peace be upon him?
            \n A-Jerusalem    B-Madinah    C-Makkah    D-Hebron""",
            "4":"""What is the proportion of water in the globe?
            \n A-60%    B-61%    C-70%    D-71%""",
            "5":"""Who is the smartest sea creatures?
            \n A-Dolphin    B-Shark    C-Whale    D-Octopus""",
            "6":"""What is the largest continent in the world?
            \n A-Africa    B-Asia    C-Europe    D-North America""",
            "7":"""What is the heaviest animal on the planet?
            \n A-Elephant    B-Hippopotamus    C-Blue Whale    D-Giraffe""",
            "8":"""What is the largest seas in the world?
            \n A-Red Sea    B-Black Sea    C-Dead Sea    
            D-Mediterranean Sea""",
            "9":"""What was the first country to use the postal stamp?
            \n A-England    B-France    C-Italy    D-Germany""",
            "10":"""Who is the muezzin of the Messenger?
            \n A-Abu Bakr    B-Bilal    C-Umar    D-Uthman""",
            "11":"""A country called the country of a million martyrs?
            \n A-Egypt    B-Sudan    C-Algeria    D-Tunisia""",
            "12":"""Who is the first woman to win the Nobel Prize?
            \n A-Rigoberta Menchú    B-Malala Yousafzai    
            C-Mother Teresa    D-Marie Curie""",
            "13":"""What is the largest country in the world 
            in terms of area?
            \n A-Russia    B-Canada    C-China    D-USA""",
            "14":"""What is the largest country in the world in
              terms of population?
            \n A-India    B-China    C-USA    D-Indonesia""",
            "15":"""How old is the Earth?
            \n A-4.3 billion years    B-4.4 billion years    
            C-4.5 billion years    D-4.6 billion years""",
            "16":"""What are the two organs that continue to grow throughout
              a person's life?
            \n A-Heart and brain    B-Heart and lungs    C-Brain and liver 
                  D-Nose and ear""",
            "17":"""Who is the inventor of the light bulb?
            \n A-Thomas Edison    B-Albert Einstein    C-Isaac Newton   
              D-Charles Darwin""",
            "18":"""What is the shape of the Milky Way galaxy?
            \n A-Elliptical    B-Spiral    C-Irregular    D-Lenticular""",
            "19":"""What is the largest planet in the solar system?
            \n A-Uranus    B-Saturn    C-Jupiter    D-Neptune""",
            "20":"""What is the first mosque erected in Egypt?
            \n A-Mosque of Ahmad Ibn Tulun    B-Mosque of Ibn Tulun   
              C-Mosque of Muhammad Ali    D-Amr Ibn Al-Aas Mosque""",
            "21":"""Famously burned by Julius Caesar, one of the greatest 
            libraries of the ancient world was founded in the third 
            century BC in what Egyptian city?
            \n A-Alexandria    B-Cairo    C-Luxor    D-Aswan"""}

# random question
remaining_questions_science = list(question_dict_science.keys())
remaining_questions_sports = list(question_dict_sports.keys())
remaining_questions_general_information = list(question_dict_general_information.keys())
answer_data = random.choice(list(question_dict_science.keys()))
question_data = question_dict_science[answer_data]

# welcome to the game
print_pause("Welcome to the game of quiz")
player_name = input ("inter your name : ")
print_pause("Hello "+player_name)

# roles of game
print_pause("In this game you will be asked some questions")
print_pause("Most question will have 4 options")
print_pause("You have to choose the correct option")
print_pause("If you choose the correct option you will get 5 point")
print_pause("If you choose the wrong option, it will take away 2 point from you")
print_pause("You have to get 15 points or more to win the game")
print_pause("You will choose the field in which you want to be asked")
print_pause("let's start")



# field check function if the total score is less than 15 points you can choose another field to get more points 
# if the total score is more than 15 points you will win the game
# if the total score is less than 15 points and you choose the same field you will lose the game 
def field_check():

    # fields of game
    print("")
    print("-1 For Science")
    print("-2 For sports")
    print("-3 For general information")

    global Total_score, score
    get_userdata = input("what you want: ")
    while get_userdata not in ["1", "2", "3"]:
        print("Please choose from 1, 2, 3")
        get_userdata = input("what you want: ")
    print_pause("Okay, let's go")
# 1 of fields (science)
    if get_userdata == "1" :
# number of questions    
        for question in ["    *~  question 1  ~*", "    *~  question 2  ~*", 
                "    *~  question 3  ~*", "    *~  question 4  ~*",
                "    *~  question 5  ~*", "    *~  question 6  ~*"]:
            print("")
            print_pause(question)
            answer_data = random.choice(remaining_questions_science)
            question_data = question_dict_science[answer_data]
            print(question_data)
            

# questions
            def get_question_science(answer_data):
                global Total_score, score
                remaining_questions_science.remove(answer_data)
                if answer_data == "1":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "2":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "3":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "4":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "5":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "6":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "7":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "8":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "9":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "10":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "11":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "12":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "13":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "14":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "15":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "16":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "17":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "18":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "19":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "20":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "21":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                
            get_question_science(answer_data)
    
# 2 of fields (sports)
    elif get_userdata == "2":

# number of questions    
        for question in ["    *~  question 1  ~*", "    *~  question 2  ~*", 
                "    *~  question 3  ~*", "    *~  question 4  ~*",
                "    *~  question 5  ~*", "    *~  question 6  ~*"]:
            print("")
            print_pause(question)
            answer_data = random.choice(remaining_questions_sports)
            question_data = question_dict_sports[answer_data]
            print(question_data)

# questions
            def get_question_sports(answer_data):
                global Total_score, score
                remaining_questions_sports.remove(answer_data)
                if answer_data == "1":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "2":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "3":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "4":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "5":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "6":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "7":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "8":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "9":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "10":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "11":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "12":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "13":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "14":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "15":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "16":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "17":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "18":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "19":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "20":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "21":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                

            get_question_sports(answer_data)

# 2 of fields (general information)
    else:

# number of questions    
        for question in ["    *~  question 1  ~*", "    *~  question 2  ~*", 
                "    *~  question 3  ~*", "    *~  question 4  ~*",
                "    *~  question 5  ~*", "    *~  question 6  ~*"]:
            print("")
            print_pause(question)
            answer_data = random.choice(remaining_questions_general_information)
            question_data = question_dict_general_information[answer_data]
            print(question_data)

# questions
            def get_question_general_information(answer_data):
                global Total_score, score
                remaining_questions_general_information.remove(answer_data)
                if answer_data == "1":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

                elif answer_data == "2":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

                elif answer_data == "3":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

                elif answer_data == "4":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

                elif answer_data == "5":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

                elif answer_data == "6":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "7":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "8":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "9":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "10":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "11":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "12":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "13":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "14":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "15":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "16":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "17":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "18":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "b":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "19":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "c":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "20":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "d":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)
                elif answer_data == "21":
                    answer = input("Enter your answer: ")
                    answer = valid_input(prompt, options)
                    if answer.lower() == "a":
                        Total_score,score=corect(Total_score,score)
                    else:
                        Total_score,score=wrong(Total_score,score)

            get_question_general_information(answer_data)
    print("")
    print("your score is",Total_score)
    if Total_score >= 15:
        print("")
        print("""***********
* YOU WON *
***********""")

    else:
        print("")
        print_pause("""*************
* GAME OVER *
*************""")
       
    play_again()

# this function is to check if the user want to play again or not
def play_again():

    global Total_score 
    Total_score = 0

    print("")
    print ("do you want to play again?")
    print ("1. yes")
    print ("2. no")
    play_again_test = (input("Enter your answer: "))
    while play_again_test not in ["1","2"] :
        print("please enter a valid number")
        play_again_test = (input("Enter your answer: "))

    if play_again_test == "1":
        field_check()
    else :
        print("Thanks for playing")

# to start the game
field_check()
    

