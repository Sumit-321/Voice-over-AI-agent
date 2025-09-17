Welcome ! This is my Voice over AI agent project. Here are the steps to run the project:
1. Open the project in a folder.
2. Double click on run.bat file. This will run the flask local server in command prompt and the application will start in the browser.
3. In the application homepage, enter your message, select a voice, enter recipient's mobile number and click on "Call Now" button.
4. This will initiate a call to the receiver and play the message in call.

APIs used :
1. Elevenlabs TTS : for creating a .mp3 audio file of the message.
2. Cloudinary : for creating a public link for the audio file as Twilio does not support passing an audio file path in its parameter.
3. Twilio : for calling purpose. I was facing problem with Exotel so I used Twilio API.

Limitations :
1. Currently I am using free credits of Elevenlabs and Twilio so the APIs usage is limited.

Technical Stack :
• Frontend: HTML + JavaScript
• Backend: Python + Flask framework
• Voice API: ElevenLabs
• Telephony: Twilio

