from flask import Flask, request, render_template_string
import difflib

app = Flask(__name__)

faq = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there! Ask me anything about AI or Python.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI that allows systems to learn from data.",
    "what is python": "Python is a programming language widely used in AI and web development.",
    "what is flask": "Flask is a lightweight Python web framework."
}

questions = list(faq.keys())

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>FAQ Chatbot</title>

<style>

body{
font-family: Arial;
text-align:center;
background:#f2f2f2;
margin-top:50px;
}

.container{
background:white;
padding:30px;
border-radius:10px;
width:500px;
margin:auto;
box-shadow:0px 0px 10px rgba(0,0,0,0.2);
}

input{
width:300px;
padding:10px;
font-size:16px;
}

button{
padding:10px 20px;
background:blue;
color:white;
border:none;
font-size:16px;
}

</style>

</head>

<body>

<div class="container">

<h1>🤖 FAQ Chatbot</h1>

<form method="POST">

<input type="text" name="question" placeholder="Ask a question">

<br><br>

<button type="submit">Ask</button>

</form>

<h2>{{response}}</h2>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():

    response = ""

    if request.method == "POST":

        user_input = request.form.get("question","").lower()

        match = difflib.get_close_matches(user_input, questions, n=1, cutoff=0.6)

        if match:
            response = faq[match[0]]
        else:
            response = "Sorry, I don't know the answer."

    return render_template_string(HTML, response=response)

if __name__ == "__main__":
    app.run(debug=True)