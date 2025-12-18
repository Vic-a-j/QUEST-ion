from flask import Flask, render_template, request, session, redirect, url_for, current_app, jsonify
from flask_socketio import join_room, leave_room, send, SocketIO, emit
import random
import time
from string import ascii_uppercase
from datetime import datetime, timedelta
from timer import Timer
from questions import Questions
from monster import Monster

app = Flask(__name__)
app.config["SECRET_KEY"] = "hjhjsdahhds"
socketio = SocketIO(app)

rooms = {}

'''
Generates a unique room code of 4 characters

Preconditions:
- 'length' is an integer greater than 0

Postconditions:
- Returns a string of length length consisting of uppercase ASCII letters that does not exist as a room code in the rooms dictionary.
'''
def generate_unique_code(length):
    while True:
        code = ""
        for _ in range(length):
            code += random.choice(ascii_uppercase)

        if code not in rooms:
            break

    return code
    

'''
Redirects the user to a room (room.html) if given the correct inputs on the home page, else it renders an error message.

Preconditions:
- None

Postconditions:
- If a POST request is received with a valid name, code, and players, and if create is selected, generates a unique room code, creates a new room with the specified parameters, sets the session variables, and redirects to the room page.
- If a POST request is received with a valid name and code, and if join is selected, sets the session variables and redirects to the room page.
- Otherwise, renders the home template with any applicable error messages.
'''
@app.route("/", methods=["POST", "GET"])
def home():
    session.clear()
    if request.method == "POST":
        name = request.form.get("name")
        code = request.form.get("code")
        players = request.form.get("players")
        join = request.form.get("join", False)
        create = request.form.get("create", False)
        question_type = request.form.get("question_set")

        if not name:
            return render_template("home.html", error="Please enter a name.", code=code, name=name, players=players)

        if join != False and not code:
            return render_template("home.html", error="Please enter a room code.", code=code, name=name,
                                   players=players)

        if create != False and not players:
            return render_template("home.html", error="Amount of players not specified.", code=code, name=name,
                                   players=players)

        if create != False and question_type == "EG":
            return render_template("home.html", error="Please specify a valid question set while creating a room.",
                                   code=code, name=name,
                                   players=players)

        if join != False and question_type != "EG":
            return render_template("home.html", error="To join, you do not need to specify a question set.", code=code,
                                   name=name,
                                   players=players)
        room = code
        if create != False:
            room = generate_unique_code(4)
            currMonster = Monster()
            rooms[room] = {"currMembers":{name:None},"members": 0, "messages": [], "playerCount": int(players), "currentPlayers": int(players), "monster" : currMonster.getMonster(), "hasStart" : False, "question_type" : question_type}
        elif code not in rooms:
            return render_template("home.html", error="Room does not exist.", code=code, name=name, players=players)
        elif name in rooms[room]["currMembers"]:
            return render_template("home.html", error="The name '{}' already exists in the room.".format(name), code=code, name=name, players=players)

        if join != False and players != "":
            return render_template("home.html", error="To join, you don't need to specify amount of players.",
                                   code=code, name=name, players=players)

        session["room"] = room
        session["name"] = name
        rooms[room]["currMembers"][name] = None
        return redirect(url_for("room"))

    return render_template("home.html")


'''
Renders the room template if user was able to generate or join a room through home (prevents direct URL access)

Preconditions:
- session["room"] and session["name"] are set to valid values, and session["room"] exists as a key in the rooms dictionary.

Postconditions:
- Renders the room template with the code, messages, and monster image associated with the session["room"].
'''
@app.route("/room", methods=["POST", "GET"])
def room():
    room = session.get("room")
    if room is None or session.get("name") is None or room not in rooms:
        return redirect(url_for("home"))
    return render_template("room.html", code=room, messages=rooms[room]["messages"],
                           monsterimg=rooms[room]["monster"]["image"])


'''
Starts the game once all players have joined the room by starting a timer and displaying a new question until the timer or monster health runs out

Preconditions:
- session["room"] and session["name"] are set to valid values, and session["room"] exists as a key in the rooms dictionary.

Postconditions:
- If session["room"] does not exist as a key in the rooms dictionary, returns without doing anything.
- Starts a new timer and displays the first question.
- Loops until either the monster's health is reduced to zero or the timer reaches zero, updating the elapsed time every second and checking the monster's health status.
- If the monster's health is reduced to zero, emits a roomWins event to the room.
- If the timer reaches zero, emits a monsterWins event to the room.
'''
@socketio.on("startGame")
def startGame():
    room = session.get("room")
    timer = Timer()
    timer.set_time(rooms[room]["monster"]["difficulty"])
    timer.start()

    if room not in rooms:
        return

    displayNewQuestion()
    
    healthIsZero = False
    timerEnded = False
    while not healthIsZero and not timerEnded:
        currTime = timer.get_elapsed_time()
        hours, minutes, seconds = int(currTime["hours"]), int(currTime["minutes"]), int(currTime["seconds"])
        res = "Timer: {:02d}:{:02d}:{:02d}".format(int(hours), int(minutes), int(seconds))
        emit("elapsedTime", res, to=room)

        if hours == 0 and minutes == 0 and seconds == 0:
            timerEnded = True
            break

        if rooms[room]["monster"]["healthStatus"]["current_health"] < 150:
            healthIsZero = True
            break
        socketio.sleep(1)
    
    if healthIsZero:
        emit("roomWins", to=room)

    if timerEnded:
        emit("monsterWins", to=room)


'''
Generates and displays a new question for the user to answer.

Preconditions:
- session["room"] exists as a key in the rooms dictionary.
- rooms[session["room"]]["question_type"] is a valid question set identifier.

Postonditions:
- Generates a new question and answer using the question set specified in the current room and sets session["question"] and session["answer"] to the question and answer, respectively.
- Emits a question event to the room with the new question.
'''
@socketio.on("displayQuestion")
def displayNewQuestion():
    room = session.get("room")
    question_type = rooms[room]["question_type"]

    q = Questions(question_type)
    question = q.genarateQuestion()
    answer = q.getAnswer()

    session["question"] = question
    session["answer"] = answer

    emit("question", question)



'''
Receives input from the user and evaluetes its response to properly increase or decrease the monster's health.

Preconditions:
- session["room"] and session["name"] are set to valid values, and session["room"] exists as a key in the rooms dictionary.

Postconditions:
- If session["room"] does not exist as a key in the rooms dictionary, returns without doing anything.
- Extracts the user's answer from the data dictionary and checks it against session["answer"].
- If the answer is correct, reduces the monster's health by 100 and emits a success event to the room with the name of the user who answered correctly.
'''
@socketio.on("evaluateResponse")
def evaluateResponse(data):
    room = session.get("room")
    name = session.get("name")

    if room not in rooms:
        return

    userAnswer = data["data"]

    if userAnswer.lower() == session["answer"].lower():
        rooms[room]["monster"]["healthStatus"]["current_health"] -= 100
        emit("success", name, to=room)
        displayNewQuestion()
    else:
        if rooms[room]["monster"]["healthStatus"]["health"] > rooms[room]["monster"]["healthStatus"][
            "current_health"] + 100:
            rooms[room]["monster"]["healthStatus"]["current_health"] += 100
        emit("fail", name, to=room)
    data = rooms[room]["monster"]["healthStatus"]
    emit("health", data, to=room)


'''
Handles all the messages belonging to a room to be displayed in the front-end for all users.

Preconditions:
- data must be a dictionary with a key "data" that is a string.

Postconditions:
- Sends the content dictionary to the socket with the same name.
- Appends content to the messages list of the room. 
- Prints out the message with the name of the user and the message content.
'''
@socketio.on("message")
def message(data):
    room = session.get("room")
    if room not in rooms:
        return
    content = {
        "name": session.get("name"),
        "message": data["data"]
    }
    send(content, to=room)
    rooms[room]["messages"].append(content)
    print(f"{session.get('name')} said: {data['data']}")


'''
Clears session data after the game restarts when one is finished.

Preconditions:
- None

Postoconditions:
- Clears the session data.
'''
@socketio.on("restartGame")
def restartGame():
    session.clear()


'''
Handles the logic for joining a user to a specific room.

Preconditions:
- The room and name keys must be present in the session data.

Postconditions:
- Joins the user to the specified room. 
- Sends a message to the room that the user has joined. 
- If the number of members in the room is equal to or greater than the playerCount, emits a "startGame" message with the value True. 
- Otherwise, emits a "decreasePlayerCount" message with the value of currentPlayers. 
- Emits a "health" message with the value of data to the room
'''
@socketio.on("connect")
def connect():
    room = session.get("room")
    name = session.get("name")

    if not room or not name:
        return
    if room not in rooms:
        leave_room(room)
        return
    join_room(room)
    print(f"{name} joined room {room}")
    send({"name": name, "message": "has entered the room"}, to=room)

    rooms[room]["members"] += 1
    rooms[room]["currentPlayers"] -= 1

    if rooms[room]["members"] >= rooms[room]["playerCount"]:
        sig = not rooms[room]["hasStart"]
        print("game started")
        emit("startGame", sig, to=room)
        rooms[room]["hasStart"] = True
    else:
        emit("decreasePlayerCount", rooms[room]["currentPlayers"], to=room)
    data = rooms[room]["monster"]["healthStatus"]
    emit("health", data, to=room)


'''
Handles the logic for removing a user from  a specific room.

Preconditions:
- None

Postconditions:
- Removes the user from the room. 
- If the number of members in the room is less than or equal to 0, deletes the room. 
- Sends a message to the room that the user has left.
'''
@socketio.on("disconnect")
def disconnect():
    room = session.get("room")
    name = session.get("name")
    leave_room(room)

    if room in rooms:
        rooms[room]["members"] -= 1
        if rooms[room]["members"] <= 0:
            del rooms[room]

    send({"name": name, "message": "has left the room"}, to=room)
    print(f"{name} has left the room {room}")


if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000)
