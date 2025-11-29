from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"status": "API is running!", "message": "Welcome to my API"})

@app.route('/webhook', methods=['POST'])
def webhook():
    # Get form data (what you're sending)
    content = request.form.get('content')
    
    # You can do whatever you want with the content here
    print(f"Received: {content}")
    
    # Send back a response
    return jsonify({
        "status": "success",
        "received": content,
        "response": f"You said: {content}"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)