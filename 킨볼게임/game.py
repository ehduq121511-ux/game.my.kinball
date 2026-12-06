import random
import time

li_final=[1,2,3]
firstChoice = random.choice(li_final)
print(firstChoice)

a = 0#얘가 레전드 자기 팀임
b = 0
c = 0
question1 = 0
def whatTeam():
    attackWho = input("A팀이 공격입니다. 어디팀을 공격하시겠습니까? (1.B팀, 2.C팀): ")
    if attackWho == "B팀" or attackWho == "1":
        attackWho = 1
        print("A팀이 B팀을 공격합니다.")
        return attackWho
    elif attackWho == "C팀" or attackWho == "2":
        attackWho = 2
        print("A팀이 C팀을 공격합니다.")
        return attackWho
    
def attackisA():
    question1 = input("A팀이 공격입니다. 어디로 공격하시겠습니까? (1.왼쪽 2.중앙 3.오른쪽) : ")
    if question1 == "왼쪽" or question1 == "1":
        question1 = 1
        print("A팀이 왼쪽으로 공격합니다.")
        return question1
    elif question1 == "중앙" or question1 == "2":
        question1 = 2
        print("A팀이 중앙으로 공격합니다.")
        return question1
    else:
        question1 = 3
        print("A팀이 오른쪽으로 공격합니다.")
        return question1

def success_of_false(uuu,vvv):
    global a
    global b
    global c
    global firstChoice

    whatrandom = random.choice([1, 2, 3])
    if uuu == whatrandom:
        print("A팀이 공격에 실패했습니다.")
        print("A팀 점수: ", a)
        print("B팀 점수: ", b)
        print("C팀 점수: ", c)
        time.sleep(2)
        if vvv == 1:
            firstChoice = 2
        elif vvv == 2:
            firstChoice = 3
    else:
        print("A팀이 공격에 성공했습니다.")
        if vvv == 1:
            a += 1
            c += 1
            print("B팀 빼고 1점 흭득~!")
            print("A팀 점수: ", a)
            print("B팀 점수: ", b)
            print("C팀 점수: ", c)
            time.sleep(1)
            firstChoice = 2
        elif vvv == 2:
            a += 1
            b += 1
            print("C팀 빼고 1점 흭득~!")
            print("A팀 점수: ", a)
            print("B팀 점수: ", b)
            print("C팀 점수: ", c)
            time.sleep(1)
            firstChoice = 3

def defenseB():
    global a
    global b
    global c
    global firstChoice
    whereattackB = random.choice([1, 2, 3])
    wheredefenseA = input("B팀이 공격입니다. 어디로 수비하시겠습니까? (1.왼쪽 2.중앙 3.오른쪽) : ")

    if wheredefenseA == "왼쪽" or wheredefenseA == "1":
        wheredefenseA = 1
    elif wheredefenseA == "중앙" or wheredefenseA == "2":
        wheredefenseA = 2
    else:
        wheredefenseA = 3  

    time.sleep(3)

    if whereattackB == 1:
        print("B팀이 왼쪽으로 공격합니다.")
    elif whereattackB == 2:
        print("B팀이 중앙으로 공격합니다.")
    else:
        print("B팀이 오른쪽으로 공격합니다.")

    if whereattackB == wheredefenseA:
        print("A팀이 수비에 성공했습니다.")
        print("A팀 점수: ", a)
        print("B팀 점수: ", b)
        print("C팀 점수: ", c)
        time.sleep(2)
        firstChoice = 1
    else:
        print("A팀이 수비에 실패했습니다.")
        b += 1
        c += 1
        print("A팀 빼고 1점 흭득~!")
        print("A팀 점수: ", a)
        print("B팀 점수: ", b)
        print("C팀 점수: ", c)
        time.sleep(3)
        firstChoice = 1

def defenseC():
    global a
    global b
    global c
    global firstChoice
    whereattackB = random.choice([1, 2, 3])
    wheredefenseA = input("C팀이 공격입니다. 어디로 수비하시겠습니까? (1.왼쪽 2.중앙 3.오른쪽) : ")
    if wheredefenseA == "왼쪽" or wheredefenseA == "1":
            wheredefenseA = 1
    elif wheredefenseA == "중앙" or wheredefenseA == "2":
        wheredefenseA = 2
    else:
        wheredefenseA = 3  

    time.sleep(3)

    if whereattackB == 1:
            print("C팀이 왼쪽으로 공격합니다.")
    elif whereattackB == 2:
            print("C팀이 중앙으로 공격합니다.")
    else:
            print("C팀이 오른쪽으로 공격합니다.")

    if whereattackB == wheredefenseA:
        print("A팀이 수비에 성공했습니다.")
        print("A팀 점수: ", a)
        print("B팀 점수: ", b)
        print("C팀 점수: ", c)
        time.sleep(2)
        firstChoice = 1
    else:
        print("A팀이 수비에 실패했습니다.")
        b += 1
        c += 1
        print("A팀 빼고 1점 흭득~!")
        print("A팀 점수: ", a)
        print("B팀 점수: ", b)
        print("C팀 점수: ", c)
        time.sleep(3)
        firstChoice = 1


while a<13 and b<13 and c<13:
    if firstChoice == 1:
        whatteam = whatTeam()
        attack = attackisA()
        time.sleep(3)
        success_of_false(attack, whatteam)
    if firstChoice == 2 or firstChoice == 3:
        if firstChoice == 2:
            Bteamattack = random.choice([1, 3])
            if Bteamattack == 1:
                defenseB()
            else:
                whereattackB = random.choice([1, 2, 3])
                wheredefenseC = random.choice([1, 2, 3])
                if whereattackB == wheredefenseC:
                    print("B팀이 공격에 실패했습니다.")
                    print("A팀 점수: ", a)
                    print("B팀 점수: ", b) 
                    print("C팀 점수: ", c)
                    time.sleep(2)
                    firstChoice = Bteamattack
                else:
                    print("B팀이 공격에 성공했습니다.")
                    a += 1
                    b += 1
                    print("C팀 빼고 1점 흭득~!")
                    print("A팀 점수: ", a)
                    print("B팀 점수: ", b)
                    print("C팀 점수: ", c)
                    time.sleep(3)
                    firstChoice = 3

        if firstChoice == 3:
            Cteamattack = random.choice([1, 2])
            if Cteamattack == 1:
                defenseC()
            else:
                whereattackC = random.choice([1, 2, 3])
                wheredefenseB = random.choice([1, 2, 3])
                if whereattackC == wheredefenseB:
                    print("C팀이 공격에 실패했습니다.")
                    print("A팀 점수: ", a)
                    print("B팀 점수: ", b)
                    print("C팀 점수: ", c)
                    time.sleep(2)
                    firstChoice = Cteamattack
                else:
                    print("C팀이 공격에 성공했습니다.")
                    a += 1
                    c += 1
                    print("B팀 빼고 1점 흭득~!")
                    print("A팀 점수: ", a)
                    print("B팀 점수: ", b)
                    print("C팀 점수: ", c)
                    time.sleep(3)
                    firstChoice = 2

if a == 13:
    print("A팀이 승리했습니다.")
elif b == 13:
    print("B팀이 승리했습니다.")
else:
    print("C팀이 승리했습니다.")
time.sleep(10)