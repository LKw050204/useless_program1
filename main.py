import cv2
import numpy as np
import os

# Read the parameters from the file
paramsPath = ".//parameters.txt"
lines = []
with open(paramsPath, "r") as f:
    lines = f.readlines()
# Get the input and output paths
inputPath = lines[1].strip()
outputPath = lines[3].strip()

if __name__ == "__main__":
    # Read the input video
    cap = cv2.VideoCapture(inputPath)
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    # Create the output video
    outputVideo = []
    for index, frame in enumerate(frames):
        frame = np.array(frame, dtype=np.float32) / 255.0
        mainFrame = frame * 0.4
        for i in range(5):
            p = max(0, (index - (i + 1) * 15))
            frameAdd = np.array(frames[p], dtype=np.float32) / 255.0
            mainFrame += 0.12 * frameAdd 
        mainFrame = np.array(mainFrame * 255.0, dtype=np.uint8)
        outputVideo.append(mainFrame)
    # Write the output video
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    outputVideoWriter = cv2.VideoWriter(outputPath, fourcc, 30.0, (outputVideo[0].shape[1], outputVideo[0].shape[0]))
    for video in outputVideo:
        outputVideoWriter.write(video)
    outputVideoWriter.release()
    
    
    
    # outputVideo = frames[4100:4483]
    # # fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    # # outputVideoWriter = cv2.VideoWriter(outputPath, fourcc, 30.0, (outputVideo[0].shape[1], outputVideo[0].shape[0]))
    # # print(outputVideoWriter.isOpened())
    # # for frame in outputVideo:
    # #     outputVideoWriter.write(frame)
    # # outputVideoWriter.release()
    