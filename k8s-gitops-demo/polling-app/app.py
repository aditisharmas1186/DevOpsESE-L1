from flask import Flask, jsonify, request

app = Flask(__name__)
poll_results = {"yes": 0, "no": 0}

@app.route('/vote', methods=['POST'])
def vote():
    data = request.get_json()
    choice = data.get("choice")
    if choice in poll_results:
        poll_results[choice] += 1
        return jsonify({"message": f"Voted {choice}!"}), 200
    return jsonify({"error": "Invalid vote"}), 400

@app.route('/results', methods=['GET'])
def results():
    return jsonify(poll_results)

if __name__ == '__main__':
    print("polling app is working")
    app.run(host='0.0.0.0', port=5028)
