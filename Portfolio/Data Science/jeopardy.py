

from math import nan
import numpy.random as rand
import pandas as pd
pd.set_option('display.max_colwidth', None)
df=pd.read_csv('C:/Users/micem/Documents/Code/misc-code-projects/Portfolio/Data Science/jeopardy.csv')

print(len(df))



def find_questions_with_words(words,mode=2):
  if mode==1:
    questions_with_words=[]
    questions=df[' Question']
    inde=0
    for question in questions:
      words_found=0
      for word in words:
        word=word.lower()
        if ' ' + word + ' ' in question.lower():
          words_found+=1
      if words_found == len(words):
        questions_with_words.append(question)

    return questions_with_words
  elif mode == 2:
    questions=[]
    for entry in df.iterrows():
          words_found=0
          for word in words:
            word=word.lower()
            question=entry[1][' Question']
            if word in question:
              words_found+=1
          if words_found==len(words):
            questions.append(entry)
    return questions
          
df['float values'] = df[' Value'].str.strip().str.replace(r'[$,]', '', regex=True)
df['float values'] = df['float values'].str.strip().str.replace(r'[no value]', '0', regex=True)
df['float values']=pd.to_numeric(df['float values'])

def get_difficulty(words):
    questions=find_questions_with_words(words,2)
    total_worth=0.0
    total_num=0
    for question in questions: # type: ignore
        if total_worth+question[1]['float values']>0:
            total_worth+=question[1]['float values']
            total_num+=1
    return total_worth/total_num


def find_common_answer(words):
    questions=find_questions_with_words(words,2)
    answers={}
    for question in questions: # type: ignore
        answer=question[1][' Answer']
        try:
            answers[answer]+=1
        except:
            answers[answer]=1
    common_answer_num=0
    common_answer=''
    for answer in answers:
        if answers[answer] > common_answer_num:
            common_answer_num=answers[answer]
            common_answer=answer

    return common_answer


seed=rand.randint(1,99)
player_score=0


def get_rand_question(seed):
    seed+=4
    seed/=3
    return df.iloc[seed]



def eval_resp():
    global player_score
    user_ans=input("Answer: ")
    question=get_rand_question(seed)
    question_text=question.iloc[5]
    question_value=question["float values"]
    if user_ans=="":
        pass
    
    elif user_ans in question[' Answer'].lower():
    
                print("Correct!!!!")
                player_score+=question_value
    else:
        print("Wrong!!!!!!")
        player_score-=question_value
    print(question[' Answer'])
    print(player_score)

def quiz():
    global player_score
    while True:
        
        question_indx=rand.randint(1,len(df))
        question= df.iloc[question_indx]
        question_text=question.iloc[5]
        question_value=question["float values"]
        print("Question: "+question_text+" | Value: "+question[" Value"]+" | Catagory: "+question[" Category"])
        user_ans=input("Answer: ")

        
        if user_ans=="":
           pass
        elif user_ans in question[' Answer'].lower():
        
                    print("Correct!!!!")
                    player_score+=question_value
        else:
            print("Wrong!!!!!!")
            player_score-=question_value
        print(question[' Answer'])
        print(player_score)
        print("_______________________________________________________________________________________")


quiz()

