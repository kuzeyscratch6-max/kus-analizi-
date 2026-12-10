import streamlit as st
from google import genai
from PIL import Image
from gtts import gTTS

st.title("Kuş Duygu ve Düşünce Analizi")
client=genai.Client(api_key=st.secrets["API_KEY"])
ad=st.text_input("Kuşunun Adı Ne?", "")
foto=st.camera_input("Kuşun fotoğrafını çek")

if foto:
	resim=Image.open(foto)
	cevap=client.models.generate_content(model="gemini-3.5-flash-lite",contents=[resim, f"Bu kusun adi{ad}.Beden diline ve durusuna bakarak {ad} adli kusun dusuncesini ve istegini ciddi, net ve kesin ifadelerle Turkce anlat.Olabilir veya ggorunuyor gibi ihtimalli kelimeler ve cocuksu ses efektlerikullanma."])
	yazi= cevap.text.replace("*","").replace("#","").replace("-","").replace(":","")
	st.write(yazi)
	gTTS(text=yazi, lang="tr").save("ses.mp3")
	st.audio("ses.mp3",autoplay=True)
