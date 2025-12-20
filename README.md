<h1 align="center">QUEST-ion</h1>

<p align="center">
  <img src="https://raw.githubusercontent.com/Vic-a-j/QUEST-ion/main/static/images/dragon.png" width="800">
</p>

<p align="center">
  <b>A real-time, multiplayer, socket-based game where players cooperatively battle a shared boss as a single team.</b><br>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.12+-blue.svg?style=flat-square"/>
</p>

---

### --Overview--

**QUEST-ion** is a real-time multiplayer game originally built during college, where multiple players connect to a shared game room using socket-based communication and collectively fight a single, powerful monster. Instead of competing against each other, all connected players act as a unified group, coordinating their actions to reduce the monster’s health before it defeats them.

The game is driven by a central server that maintains authoritative game state, including player connections, monster health, damage calculations, and game status. Each client sends an action to damange the monster, by answering the prompt they are given, which then the answers are processes and broadcasts state updates to all connected players in real time. This ensures that every participant sees the same evolving battle and the game remains across the entire group.

The current version of the project is a slight refactor of the original implementation.

---

### --How To Play--

In order to play the game you can run `app.py` locally or run it inside Docker. Once the application is running - you can see the game status on `localhost:5000` where the host needs to then create a room for people to join.

Once the room is created, clients within the same network must connect through the host's IPv4 address and port 5000.
For example: "http://192.134.1.236:5000"

#### 1️⃣ Host needs to create a room
This is where the current application is running `app.py` and the image below is what the host sees. The host must select:
1) Name
2) Room Code
3) Question Set
4) Number of Players

<p align="center">
  <img src="src/static/images/question_start_game.png" width="800">
</p>

#### 2️⃣ All players must join the room, provided by the host
Once the game starts, the game will continue to wait until all the players join to play the game. The state of this screen is shown below. At the top left is the code that players must insert inside the `Room Code` to join the room to play.

<p align="center">
  <img src="src/static/images/question_in_game_wait.png" width="800">
</p>

#### 3️⃣ Everyone answers all questions before the timer runs out
After all players have joined the game, they must answer the prompted questions displayed in their screen at the bottom. Everyone needs to answer as many problems correctly in order to bring the monster's health and win the game.

<p align="center">
  <img src="src/static/images/question_in_game.png" width="800">
</p>

---

### Testing
This is a dockerized **python-3.12** and can be ran with **Makefile** commands as follows:

1) _"make ps"_ -> ```docker-compose ps```

2) _"make build"_ -> ```docker-compose build```

3) _"make build-clean"_ -> ```docker-compose build-clean```

4) _"make exec"_ -> ```docker-compose exec server bash```

5) _"make up"_ -> ```docker-compose up```

6) _"make up-test"_ -> ```docker-compose up test```

7) _"make down"_ -> ```docker-compose down```


Testing can be done inside of the container. Once it's spun up you can exec into it and run tests there.

```
1) Make a build or new clean build.
2) Exec into the container.
3) Inside the container run commands: `python3.12 -m pytest tests`
```