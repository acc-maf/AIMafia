from langchain.schema import HumanMessage
from langchain_community.chat_models.gigachat import GigaChat
from random import shuffle, randint
from promts import promt
from sys import exit
from time import sleep

chat = GigaChat(credentials='ODJkMWY2OGYtNGY3My00ODlhLWI1YjQtMDcwZjM2MzhiNzNjOjYyZmY0YzMyLWFhNmMtNDk4Zi1hNGE5LWYyMTBkYTgxOWMyOA==', verify_ssl_certs=False)


class player:
    def __init__(self, num, role, speech: str = '', live: bool = True):
        self.role = role
        self.live = live
        self.speech = speech
        self.num = num

    def kill(self):
        cnt = 0
        while cnt < 4:
            m = []
            m.append(HumanMessage(self.speech))
            kill = chat(m).content
            for i in range(1, 6):
                if str(i) in kill:
                    if pls[i-1].live == True:
                        return i
            cnt += 1
        killrand = randint(1, 6)
        print('!!!Выбор рандома')
        return killrand

    def find(self, kill1):
        if self.live == False:
            return 0
        cnt = 0
        while cnt < 3:
            m = []
            m.append(HumanMessage(self.speech))
            vote = chat(m).content
            for i in range(1, 6):
                if str(i) in vote:
                    if pls[i-1].live == True:
                        return i
            cnt += 1
        return 0

    def check(self):
        if self.live == True:
            cnt = 0
            br = 0
            checkstr = ''
            while cnt < 5:
                m = []
                m.append(HumanMessage(self.speech))
                checkstr = chat(m).content
                for i in range(1, 6):
                    if str(i) in checkstr:
                        check = i
                        br = 1
                        break
                if br == 1:
                    break
                cnt += 1
            maf = roles.index("мафия")
            if check == maf:
                self.speech += f'Ты узнал, что игрок #{check} мафия. Обязательно расскажи об этом всем. '
            elif check == 0:
                self.speech += f'Ты не стал проверять игроков. '
            else:
                self.speech += f'Ты узнал, что игрок #{check} НЕ мафия. Обязательно расскажи об этом всем. '
            return check
        else:
            return 0

    def day1(self):
        if self.live == True:
            m = []
            m.append(HumanMessage(self.speech+promt['d0']))
            o = chat(m, stop=['\n']).content
            print(self.num, o)
            return o
        else:
            return ''

    def day2(self):
        if self.live == True:
            m = []
            m.append(HumanMessage(self.speech))
            o = chat(m, stop=['\n']).content
            print(self.num, o)
            return o
        else:
            return ''


# тасовка ролей
roles = ['мирный житель', 'шериф', 'мирный житель', 'мафия', 'мирный житель', 'мирный житель']
shuffle(roles)
print(*roles, sep=', ')

pl1, pl2, pl3, pl4, pl5, pl6 = '', '', '', '', '', ''
pls = [pl1, pl2, pl3, pl4, pl5, pl6]
# раздача ролей + правила
for i in range(len(pls)):
    pls[i] = player(num=i+1, role=roles[i], speech=promt['rules']+promt['s1']+str(i+1)+promt['s2']+roles[i]+promt['s3'])
#чат дня
for i in range(len(pls)):
    reply = pls[i].day1()
    sleep(5)
    for j in range(i, len(pls)):
        if randint(1, 4) != 3: # часть информации "забывается"
            pls[j].speech += reply
    for j in range(i-1, 0, -1):
        if randint(1, 4) != 3: # часть информации "забывается"
            pls[j].speech += reply

#ночь
#мафия
pls[roles.index("мафия")].speech += "напиши ТОЛЬКО номер(1-6) игрока-шерифа И НИЧЕГО БОЛЕЕ"
kill1 = pls[roles.index("мафия")].kill()
print('Первая ночь. Был убит игрок №', kill1)
#шериф
pls[roles.index("шериф")].speech += promt['vote'] + f"and not {roles.index("шериф")}"
check1 = pls[roles.index("шериф")].check()
print('Первая ночь. Был проверен игрок №', check1)


pls[kill1-1].live = False
#endgame
if pls[roles.index("мафия")].live == False:
    print('Мирные жители выиграли!')
    exit(0)

replies1 = []

#день 2: кто живой?
lives = []
for i in pls:
    if i.live == True:
        lives.append(i.num)
print('Живые: ')
print(*lives, sep=' ')
print()
sleep(5)

#день 2: обвинения
for i in range(len(pls)):
    if pls[i].role != 'мафия':
        pls[i].speech += promt['ded1'] + str(kill1) + promt['ded2']
    else:
        pls[i].speech += 'Обвини кого-нибудь КРОМЕ СЕБЯ в том, что он мафия. Скажи, что ты - не мафия. '
    replies1.append(pls[i].day2())
    sleep(5)

#день 3: обновление инфы
for i in range(6):
    if randint(1, 4) != 3:  # часть информации "забывается"
        for j in range(i, len(pls)):
            if randint(1, 4) != 3: # часть информации "забывается"
                pls[j].speech += replies1[j]

votess = []
#Голосование
for i in range(len(pls)):
    pls[i].speech += promt['vote']
    votess.append(pls[i].find(kill1))
    print(votess)
true_votess = []
for i in votess:
    if i != 0:
        true_votess.append(i)
kick1 = max(set(true_votess), key=true_votess.count)
print('После первого голосования был кикнут игрок №', kick1)
sleep(5)

if kick1 != 0:
    pls[kick1-1].live = False
#endgame
    if pls[roles.index("мафия")].live == False:
        print('Мирные жители выиграли!')
        exit(0)

#ночь
#мафия
pls[roles.index("мафия")].speech += "напиши ТОЛЬКО номер(1-6) игрока-шерифа И НИЧЕГО БОЛЕЕ"
kill2 = pls[roles.index("мафия")].kill()
print('Вторая ночь. Был убит игрок №', kill2)
#шериф
pls[roles.index("шериф")].speech += promt['vote'] + f"and not {roles.index("шериф")}"
check2 = pls[roles.index("шериф")].check()
print('Вторая ночь. Был проверен игрок №', check2)
sleep(5)

pls[kill2-1].live = False
#endgame
if pls[roles.index("мафия")].live == False:
    print('Мирные жители выиграли!')
    exit(0)

replies2 = []

#день 3: кто живой?
lives2 = []
for i in pls:
    if i.live == True:
        lives2.append(i.num)
print('Живые: ')
print(*lives2, sep=' ')

#день 3: обвинения
for i in range(len(pls)):
    if pls[i].role != 'мафия':
        pls[i].speech += promt['ded1'] + str(kill2) + promt['ded2']
    else:
        pls[i].speech += 'Обвини кого-нибудь КРОМЕ СЕБЯ в том, что он мафия. '
    replies2.append(pls[i].day2())
    sleep(5)

#день 3: обновление инфы
for i in range(6):
    if randint(1, 4) != 3:  # часть информации "забывается"
        for j in range(i, len(pls)):
            if randint(1, 4) != 3: # часть информации "забывается"
                pls[j].speech += replies2[j]

votes = []
#Голосование
for i in range(len(pls)):
    pls[i].speech += promt['vote']
    votes.append(pls[i].find(kill1))
    print(votes)
true_votes = []
for i in votes:
    if i != 0:
        true_votes.append(i)
try:
    kick2 = max(set(true_votes), key=true_votes.count)
except:
    print('Нейросеть не может закончить эту игру, простите')
    exit(0)
print('После второго голосования был кикнут игрок №', kick2)

pls[kick2-1].live = False
#endgame
if pls[roles.index("мафия")].live == False:
    print('Мирные жители выиграли!')
else:
    print('Мафия выиграла!')