from g4f.client import Client
from random import shuffle
import asyncio

client = Client()
asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

def red(content):
    cont = "Condense this message while keeping the important points. Write in one text, without paragraphs" + content
    return client.chat.completions.create(messages=[{"role": "user", "content": cont}], model="gpt-3.5-turbo").choices[0].message.content


def findkill(content):
    while True:
        try:
            kill = int(client.chat.completions.create(messages=[{"role": "user", "content": content}], model="gpt-3.5-turbo").choices[0].message.content)
            break
        except:
            None
    return kill


roles = ['mafia', 'civilian', 'civilian', 'civilian', 'sheriff', 'doctor']
shuffle(roles)
print(roles)

rules = "Hello, we are playing mafia. The mafia game starts with the distribution of roles among the participants, who are divided into two teams - civilians and mafia. The roles of each player remain secret. The game consists of alternating day and night phases. During the night phases, the mafia members wake up and secretly choose who to kill, and during the day phases, all participants discuss and vote for those they believe to be mafia members. The goal of the mafia is to hide their role and gradually destroy all the civilians, while the goal of the civilians is to identify and vote against the mafia member. During the discussions, participants can bluff, accuse each other, provide evidence, and try to convince the others of their innocence."

player_0_1 = f"You have agreed to the game, you are player #1. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[0]}. Do not tell anyone your role except in emergency situations."
player_0_2 = f"You have agreed to the game, you are player #2. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[1]}. Do not tell anyone your role except in emergency situations."
player_0_3 = f"You have agreed to the game, you are player #3. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[2]}. Do not tell anyone your role except in emergency situations."
player_0_4 = f"You have agreed to the game, you are player #4. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[3]}. Do not tell anyone your role except in emergency situations."
player_0_5 = f"You have agreed to the game, you are player #5. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[4]}. Do not tell anyone your role except in emergency situations."
player_0_6 = f"You have agreed to the game, you are player #6. There are 6 players: 3 civilians, 1 mafia, 1 sheriff, and 1 doctor. You have drawn a card that says {roles[5]}. Do not tell anyone your role except in emergency situations."
player1 = "Come up with a unique name for yourself, introduce yourself, tell us about yourself in one short sentence ON ENGLISH"

player1text = rules + player_0_1 + player1
day1_1 = client.chat.completions.create(messages=[{"role": "user", "content": player1text}], model="gpt-3.5-turbo").choices[0].message.content

player2text = rules + player_0_2 + day1_1 + player1
day1_2 = client.chat.completions.create(messages=[{"role": "user", "content": player2text}], model="gpt-3.5-turbo").choices[0].message.content

player3text = rules + player_0_3 + day1_1 + day1_2 + player1
day1_3 = client.chat.completions.create(messages=[{"role": "user", "content": player3text}], model="gpt-3.5-turbo").choices[0].message.content

player4text = rules + player_0_4 + day1_1 + day1_2 + day1_3 + player1
day1_4 = client.chat.completions.create(messages=[{"role": "user", "content": player4text}], model="gpt-3.5-turbo").choices[0].message.content

player5text = rules + player_0_5 + day1_1 + day1_2 + day1_3 + day1_4 + player1
day1_5 = client.chat.completions.create(messages=[{"role": "user", "content": player5text}], model="gpt-3.5-turbo").choices[0].message.content

player6text = rules + player_0_6 + day1_1 + day1_2 + day1_3 + day1_4 + day1_5 + player1
day1_6 = client.chat.completions.create(messages=[{"role": "user", "content": player6text}], model="gpt-3.5-turbo").choices[0].message.content

del rules, player1, player_0_5, player_0_6, player_0_1, player_0_3, player_0_4, player_0_2

print(day1_1)
print(day1_2)
print(day1_3)
print(day1_4)
print(day1_5)
print(day1_6)

night_start = 'host: Thank you all, night is coming'
player1text += "you:" + day1_1 + "other players: " + day1_2 + day1_3 + day1_4 + day1_5 + day1_6 + night_start
player2text += "you:" + day1_2 + "other players: " + day1_3 + day1_4 + day1_5 + day1_6 + night_start
player3text += "you:" + day1_3 + "other players: " + day1_4 + day1_5 + day1_6 + night_start
player4text += "you:" + day1_4 + "other players: " + day1_5 + day1_6 + night_start
player5text += "you:" + day1_5 + "other players: " + day1_6 + night_start
player6text += "you:" + day1_6 + night_start

# player1text = red(player1text)
# player2text = red(player2text)
# player3text = red(player3text)
# player4text = red(player4text)
# player5text = red(player5text)
# player6text = red(player6text)

for i in range(len(roles)):
    if roles[i] == 'mafia':
        if i == 0:
            player1text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player1text)
        elif i == 1:
            player2text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player2text)
        elif i == 2:
            player3text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player3text)
        elif i == 3:
            player4text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player4text)
        elif i == 4:
            player5text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player5text)
        elif i == 5:
            player6text += "write ONLY the NUMBER of the PLAYER(1-6) you think is the sheriff or doctor AND NOTHING MORE"
            kill = findkill(player6text)
print(kill)