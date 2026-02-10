# -*- coding: utf-8 -*-
"""
Created on Thu Feb  5 08:29:09 2026

@author: Alfredo
"""

import cv2
from moviepy import VideoFileClip
import pygame
videoReal = "god.mp4"
videoR = VideoFileClip(videoReal)
audio = videoR.audio
pygame.mixer.init()
audio.write_audiofile("temp_audio.wav")
pygame.mixer.music.load("temp_audio.wav")
pygame.mixer.music.play()
video = cv2.VideoCapture("god.mp4")
fps = video.get(cv2.CAP_PROP_FPS)
tiempo = int(80000/fps)

while (True):
    f,frame = video.read()
    if f == True:
        cv2.namedWindow("Frame",cv2.WINDOW_NORMAL)
        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('a'):
            break
    else:
        break