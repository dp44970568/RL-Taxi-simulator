from flask import Flask, render_template, jsonify
from rl.env import TaxiEnv
from rl.agent import QAgent

app = Flask(__name__)

env = TaxiEnv()
agent = QAgent()

# Load trained model safely
try:
    agent.load()
    agent.epsilon = 0
except FileNotFoundError:
    print("⚠️ Train the model first!")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/run")
def run():
    state = env.reset()
    done = False
    steps = []

    while not done:
        action = agent.choose_action(state)  # ✅ FIXED
        next_state, reward, done = env.step(action)

        steps.append({
            "state": state,
            "action": int(action),
            "reward": reward
        })

        state = next_state

    return jsonify(steps)

if __name__ == "__main__":
    app.run(debug=True)