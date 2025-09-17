import flask
import flask_cors
import os
import elevenlabs, elevenlabs.client
import cloudinary, cloudinary.uploader
import twilio, twilio.rest
import dotenv
import threading, webbrowser

# Creating app instance
app = flask.Flask(__name__)
flask_cors.CORS(app)
dotenv.load_dotenv()
# Loading API keys
elevenlabs_api_key = os.getenv("elevenlabs_api_key")
cloudinary_cloud_name = os.getenv("cloudinary_cloud_name")
cloudinary_api_key = os.getenv("cloudinary_api_key")
cloudinary_api_secret = os.getenv("cloudinary_api_secret")
twilio_account_sid = os.getenv("twilio_account_sid")
twilio_auth_token = os.getenv("twilio_auth_token")

voice_id_name_dict= {"21m00Tcm4TlvDq8ikWAM": "Rachel",
 "2EiwWnXFnvU5JabPnv8n": "Clyde",
 "CwhRBWXzGAHq8TQ4Fs17": "Roger",
 "EXAVITQu4vr4xnSDxMaL": "Sarah",
 "FGY2WhTYpPnrIDTdsKH5": "Laura",
 "GBv7mTt0atIp3Br8iCZE": "Thomas",
 "IKne3meq5aSn9XLyUdCD": "Charlie",
 "JBFqnCBsd6RMkjVDRZzb": "George",
 "N2lVS1w4EtoT3dr4eOWO": "Callum",
 "SAz9YHcvj6GT2YYXdXww": "River",
 "SOYHLrjzK2X1ezoPC6cr": "Harry",
 "TX3LPaxmHKxFdv7VOQHJ": "Liam",
 "Xb7hH8MSUJpSbSDYk0k2": "Alice",
 "XrExE9yKIg1WjnnlVkGX": "Matilda",
 "bIHbv24MWmeRgasZH58o": "Will",
 "cgSgspJ2msm6clMCkdW9": "Jessica",
 "cjVigY5qzO86Huf0OWal": "Eric",
 "iP95p4xoKVk53GoZ742B": "Chris",
 "nPczCjzI2devNBz1zQrb": "Brian",
 "onwK4e9ZLuTAKqWW03F9": "Daniel",
 "pFZP5JQG7iQjIQuC4Bku": "Lily",
 "pqHfZKP75CvOlQylNhV4": "Bill"}

@app.route("/", methods= ["GET", "POST"])
def home():
    return flask.render_template("home.html", voice_id_name_dict= voice_id_name_dict)
    
@app.route("/make_call", methods= ["GET", "POST"])
def make_call():
    print("Request method is :", flask.request.method)
    data_dict= flask.request.get_json()
    message= data_dict.get("message")
    voice_id= data_dict.get("voice_id")
    to_number= data_dict.get("to_number")
    print("Message is :", message)
    print("Voice ID is :", voice_id, "and Name is :", voice_id_name_dict[voice_id])
    # Generating Speech from text
    client = elevenlabs.client.ElevenLabs(api_key= elevenlabs_api_key)
    audio = client.text_to_speech.convert(text= message, voice_id= voice_id, model_id= "eleven_multilingual_v2", output_format= "mp3_44100_128")
    elevenlabs.save(audio= audio, filename= os.path.join(os.getcwd(), "output_audio.mp3"))
    
    # Creating a public URL of audio file
    cloudinary.config(cloud_name = cloudinary_cloud_name, api_key = cloudinary_api_key, api_secret = cloudinary_api_secret, secure= True)
    audio_path= os.path.join(os.getcwd(), "output_audio.mp3")
    result= cloudinary.uploader.upload(file= audio_path, public_id= "my_audio_file", overwrite= True, resource_type= "auto")
    audio_public_url= result["secure_url"]
    print("Audio Public URL is :", audio_public_url)

    from_number = "+14647688637"
    to_number = "+91" + to_number
    # Initialize Twilio client
    client = twilio.rest.Client(username= twilio_account_sid, password= twilio_auth_token)
    # Making the call
    call = client.calls.create(to= to_number, from_= from_number, twiml= f"<Response><Play>{audio_public_url}</Play></Response>")
    print(f"Call initiated: {call.sid}")

    return flask.jsonify({"status" : 200})
    
    

if __name__ == "__main__":
    port= 5000
    url= "http://127.0.0.1:{0}/".format(port)
    threading.Timer(1.05, lambda: webbrowser.open(url)).start()
    app.run(port= port, debug= True, use_reloader= False, threaded= True)