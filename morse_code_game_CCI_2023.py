# Krrish Gayash

import pyaudio
import numpy as np

import time

morse_eng = "hello"
choice=0

volume = 0.5  # range [0.0, 1.0]
fs = 44100  # sampling rate, Hz, must be integer
duration = 5.0  # in seconds, may be float
f = 440.0  # sine frequency, Hz, may be float

def morsify(m):
    play = pyaudio.PyAudio()
    stream = play.open(format=pyaudio.paFloat32, channels=1, rate=fs, output=1)

    for i in m:
        if i == "•":
            samples = (np.sin(2 * np.pi * np.arange(fs * 0.1) * f / fs)).astype(np.float32)
            output_bytes = (volume * samples).tobytes()
            stream.write(output_bytes)
            time.sleep(0.5)
            
        if i == "–":
            samples = (np.sin(2 * np.pi * np.arange(fs * 0.3) * f / fs)).astype(np.float32)
            output_bytes = (volume * samples).tobytes()
            stream.write(output_bytes)
            time.sleep(0.5)

    stream.close()
    play.terminate()

morse = {"a" : "•–" , "b" : "–•••" , "c" : "–•–•" , "d" : "–••" , "e" : "•" , "f" : "••–•" , "g" : "––•" , "h" : "••••" , "i" : "••" , "j" : "•–––" , "k" : "–•–" , "l" : "•–••" , "m" : "––" , "n" : "–•" , "o" : "–––" , "p" : "•––•" , "q" : "––•–" , "r" : "•–•" , "s" : "•••" , "t" : "–" , "u" : "••–" , "v" : "•••–" , "w" : "•––" , "x" : "–••–" , "y" : "–•––" , "z" : "––••"}      

print("Please guess the English translation for the Morse Code given: ")

for i in morse_eng:
    morsify(morse[i])
    time.sleep(1)
    print(morse[i],end=" ")
print("\n")
    


    
