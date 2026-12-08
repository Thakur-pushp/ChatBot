from flask import Flask,render_template,request,redirect,url_for
import os
from dotenv import load_dotenv
load_dotenv()
from google import genai
from google.genai import errors
import markdown, bleach

app = Flask(__name__)
client = genai.Client(api_key= os.getenv("GEMINI_API_KEY"))
chat = client.chats.create(model="gemini-3.5-flash-lite")

chathistory = []

@app.route('/',methods=['GET','POST'])
def home():
    user = ''
    reply=''
    if request.method == 'POST':
        user = request.form.get('querry', '').strip()
        try:
            raw_reply = chat.send_message(user).text
            reply = markdown.markdown(raw_reply, extensions=["fenced_code","tables"])
            reply = bleach.clean(reply, tags=["p", "br", "strong", "em", "h1", "h2", "h3","ul", "ol", "li", "pre", "code", "blockquote","a", "hr", "table", "thead", "tbody", "tr", "th", "td"],attributes={"a": ["href", "title"]},protocols=["http", "https", "mailto"],strip=True)
            chathistory.append({"role":"user", "message":user})
            chathistory.append({"role":"bot", "message":reply})
            print(chathistory)
        except errors.ServerError:
            reply = "Server is Busy Please Try again Later"
        except errors.APIError as e:
            reply = f'API ERROR {e.code}: {e.message}'
    return render_template('index.html',user=user,reply=reply,chathistory=chathistory)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)