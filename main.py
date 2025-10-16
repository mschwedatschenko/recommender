import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('dataset.csv')

print (df.head())

filename = 'dataset.csv'

class song:
    def __init__(self, num, track_id,artists,album_name,track_name,popularity,duration_ms,explicit,danceability,energy,key,loudness,mode,speechiness,acousticness,instrumentalness,liveness,valence,tempo,time_signature,track_genre):
        self.num = num
        self.track_id = track_id
        self.artists = artists  
        self.album_name = album_name    
        self.track_name = track_name
        self.popularity = popularity    
        self.duration_ms = duration_ms
        self.explicit = explicit
        self.danceability = danceability
        self.energy = energy
        self.key = key
        self.loudness = loudness
        self.mode = mode
        self.speechiness = speechiness
        self.acousticness = acousticness
        self.instrumentalness = instrumentalness
        self.liveness = liveness
        self.valence = valence
        self.tempo = tempo
        self.time_signature = time_signature
        self.track_genre = track_genre

songs = []
for _, row in df.iterrows():
    songs.append(song(*row))

userInput = input("Enter a track name for recommendations: ")

for s in songs:
    if s.track_name.lower() == userInput.lower():
        if s.tempo = userInput.tempo:
            print(f"Recommended Track: {s.track_name} by {s.artists}")
