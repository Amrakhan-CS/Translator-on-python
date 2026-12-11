##from deep_translator import MyMemoryTranslator

#text = input("English me likho : ")
#result= MyMemoryTranslator(source = 'en-GB',target = 'ur-PK').translate(text)
##print("urdu me : ", result)###

from deep_translator import MyMemoryTranslator
import tkinter as tk
from gtts import gTTS
import os 

window = tk.Tk()
window.title("tanslator")
window.geometry("350x300")

entry = tk.Entry(window, width= 35)
entry.pack(pady=10)

result_Label = tk.Label(window, text = "", font=("Arial", 16))
result_Label.pack(pady= 10)

def translate():
    eng = entry.get()
    urdu =MyMemoryTranslator(source = 'en-GB', target = 'ur-PK').translate(eng)
    result_Label.config(text= urdu)
def copy_it():
    window.clipboard_clear()
    window.clipboard_append(result_Label.cget("text"))

def speak():
    tts = gTTS (text = result_Label.cget("text"), lang = 'ur')
    tts.save("urdu.mp3")
    os.system("start urdu.mp3")

tk.Button(window, text= "translate" , command=translate).pack(pady = 5)
tk.Button(window, text = "copy", command = copy_it).pack(pady = 5)
tk.Button(window , text = "speak it", command = speak).pack(pady = 5)

window.mainloop()