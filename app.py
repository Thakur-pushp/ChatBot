from flask import Flask,render_template,request,redirect,url_for
import os
from dotenv import load_dotenv
load_dotenv()
from google import genai
from google.genai import errors

app = Flask(__name__)
client = genai.Client(api_key= os.getenv("GEMINI_API_KEY"))
chat = client.chats.create(model="gemini-3.5-flash-lite")

@app.route('/',methods=['GET','POST'])
def home():
    userlst = []
    replylst = []
    user = ''
    reply=''
    if request.method == 'POST':
        userlst.append(user)
        replylst.append(reply)
        user = request.form.get('querry', '').strip()
        try:
            reply = chat.send_message(user)
        except errors.ServerError:
            reply = "Server is Busy Please Try again Later"
        except errors.APIError as e:
            reply = f'API ERROR {e.code}: {e.message}'
        reply = reply.text
    return render_template('index.html',user=user,reply=reply)


if __name__ == '__main__':
    app.run(debug=True)