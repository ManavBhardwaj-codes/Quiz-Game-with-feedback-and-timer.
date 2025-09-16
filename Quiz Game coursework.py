from tkinter import *
import random
import time
import csv
window=Tk()
window.title("Quiz Game")
window.state("zoomed")

counter=0
timer_running=False
def main_menu():
    # Building the main menu screen.
    global Current_Question,score
    Current_Question=0
    score=0
    for widget in window.winfo_children():
        widget.destroy()

    Start_Quiz=Button(window,text="Start Quiz",font=("Comic Sans MS",50,"bold italic"),padx=100,pady=10,width=10,bg="grey",command=Create_Timer,relief="raised",border=20)
    Start_Quiz.place(relx=0.5,rely=0.5,anchor="center")
    Quiz_title_Label=Label(window,text="Quiz Game!",bg="green",padx=50,font=("Comic Sans MS",25,"bold italic"))
    Quiz_title_Label.place(relx=0.5,rely=0,anchor="n")
class question:
    def __init__(self,question,options,correct_answer):
        self.question=question
        self.options=options
        self.correct_answer=correct_answer
    def quiz_interface(self):
        global x,Questions,values,Current_Question
        #Creating Question Layout, and sytem to access questions.
        Current_Question+=1
        Question=Label(window,text=self.question,bg="red",font=("Comic Sans MS",25,"bold italic"),padx=50,pady=25)
        Question.place(relx=0.5,rely=0.3,anchor="center")
        Submit_Button=Button(window,text="Submit Answer",command=self.check_answer,font=("Comic Sans MS",15,"bold italic"),relief="ridge",border=5)
        Submit_Button.place(relx=0.65,rely=0.8,anchor="center")
        x=IntVar()
        values=[1,2,3,4]
        for i in range(len(Questions)):
            for j in range(len(Questions[Current_Question-1].options)):  
                RadioButton=Radiobutton(window,variable=x,value=values[j],text=(Questions[Current_Question-1].options)[j],
                                        font=("Comic Sans MS",15,"bold italic"),height=1,relief="ridge",border=5,padx=2)
                RadioButton.place(relx=0.5,rely=0.4+(j+1)*0.1,anchor="center")
            Question.config(text=Questions[Current_Question-1].question)
    def check_answer(self):
        global counter,score,Displayed_Timer,No_Button_Pressed
        #Check if the user has selected something / Validation.
        No_Button_Pressed=Label(window,text="Please press a button before submitting!")
        No_Button_Pressed.place(relx=0.62,rely=0.7,anchor="center")
        No_Button_Pressed.place_forget()
        if x.get() in values:
            if counter>=1:
                No_Button_Pressed.place_forget()
                #Find the correct answer
            for i in range(len(Questions[Current_Question-1].options)):
                if(Questions[Current_Question-1].options)[i]==Questions[Current_Question-1].correct_answer:
                    value=i+1
                    break
                #Check if the user has selected the correct answer.
            if x.get()==value:
                score+=1
                #Check if Quiz has finished.
                if Current_Question==len(Questions):
                    results()
                else:
                    for widget in window.winfo_children():
                        if widget!=Displayed_Timer:
                            widget.destroy()
                    Questions[0].quiz_interface()
            else:
                if Current_Question==len(Questions):
                    results()
                else:
                    for widget in window.winfo_children():
                        if widget!=Displayed_Timer:
                            widget.destroy()
                    Questions[0].quiz_interface()
        else:
            No_Button_Pressed=Label(window,text="Please press a button before submitting!",font=("Comic Sans MS",10,"bold italic"))
            No_Button_Pressed.place(relx=0.65,rely=0.72,anchor="center")
            counter+=1

def Create_Timer():
    # Destroy all Widgets before going onto Question Interface.
    global time_tracker,Displayed_Timer
    for widget in window.winfo_children():
        widget.destroy()
    Questions[0].quiz_interface()
    time_tracker=DoubleVar()
    Displayed_Timer=Label(window,textvariable=time_tracker,bg="blue",padx=50,pady=25,font=("Comic Sans MS",25,"bold italic"),relief="raised",border=10)
    Displayed_Timer.place(relx=0.5,rely=0.1,anchor="center")
    if timer_running:
        pass
    else:
        timer()
def timer():
    global time_tracker,timer_running
    # Adds 0.1 Seconds onto the timer every 100 milliseconds.
    time_tracker.set(round(time_tracker.get()+0.1,1))
    window.after(100,timer)
    timer_running=True
def results():
    #Destroy all Widgets (e.g. RadioButtons, Question labels, etc before going onto results.)
    for widget in window.winfo_children():
        widget.destroy()
    # Creating Results Labels.
    Score_Label=Label(window,text="You got: "+str(score)+"/"+str(len(Questions))+" Questions right!",font=("Comic Sans MS",25,"bold italic"))
    Score_Label.place(relx=0.5,rely=0.4,anchor="center")
    Percentage_Correct=(score/len(Questions))*100
    Percentage_Label=Label(window,text="Your percentage is: "+str(round(Percentage_Correct))+str("%"),font=("Comic Sans MS",25,"bold italic"))
    Percentage_Label.place(relx=0.5,rely=0.5,anchor="center")
    Time_Taken_Label=Label(window,text="You took "+str(time_tracker.get())+" Seconds to complete the quiz!",font=("Comic Sans MS",25,"bold italic"))
    Time_Taken_Label.place(relx=0.5,rely=0.6,anchor="center")
    Feedback_Label=Label(window,font=("Comic Sans MS",25,"bold italic"))
    # Determine feedback to give based on Percentage.
    if Percentage_Correct>=0 and Percentage_Correct<30:
        Feedback_Label.config(text="You can improve on the next one!")
    elif Percentage_Correct>=30 and Percentage_Correct<60:
        Feedback_Label.config(text="Not too bad! You can always improve though!")
    elif Percentage_Correct>=60 and Percentage_Correct<90:
        Feedback_Label.config(text="That is a good score!")
    else:
        Feedback_Label.config(text="Wow! You did Amazing!")
    
    Feedback_Label.place(relx=0.5,rely=0.7,anchor="center")
    Main_Menu_Button=Button(window,text="Return to Main Menu",command=main_menu,bg="green",font=("Comic Sans MS",25,"bold italic"))
    Main_Menu_Button.place(relx=0.5,rely=0.8,anchor="center")
Questions=[question("How tall is Mountain Everest in Metres?",["8848","7892","8822","10,232"],"8848"),
                               question("What is the third planet from the sun?",["Earth","Mars","Jupiter","Venus"],"Earth"),
                               question("How many Continents are there?",["5","6","7","8"],"7"),
                               question("Which continent is home to World's largest desert?",["Asia","Africa","Antarctica","South America"],"Antarctica"),
                               question("What is the Capital of Thailand?",["Bangkok","Beijing","New Delhi","Tokyo"],"Bangkok"),
                               question("Which Gas makes up majority of Earth's atmoshphere?",["Oxygen","Carbon Dioxide","Nitrogen","Methane"],"Nitrogen")]
main_menu()

window.mainloop()
    

