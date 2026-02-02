📌 Project Overview

This project implements a real-time object detection and logging system that continuously monitors a live video stream and records when each object first appears during a recording session. The system automatically detects multiple object categories, captures visual evidence, and maintains a structured time-based log for analysis and verification.

🚩 Problem Statement

In many real-world scenarios such as surveillance, activity monitoring, smart environments, and automated reporting, it is not enough to simply detect objects. There is a need to track object presence over time, record when they appear, and store evidence in an organized and reliable manner. Traditional detection systems lack temporal logging and structured object tracking.

💡 Solution Approach

To overcome this, a deep learning–based object detection pipeline was designed using a pretrained YOLO model and OpenCV. The system processes live video frames, detects objects in real time, logs the first appearance timestamp of each unique object class, and stores cropped images for validation, while avoiding duplicate entries.

🛠️ Technologies Used

Python

OpenCV

YOLOv8 (Pretrained Object Detection Model)

Deep Learning

Computer Vision

⚙️ System Workflow

Start a timed recording session using a live webcam feed

Process video frames in real time

Detect multiple objects using YOLOv8

Identify new object classes appearing in the frame

Record the first appearance timestamp for each object

Capture and store cropped images of detected objects

Maintain a structured log mapping objects to timestamps

✨ Key Features

Real-time multi-object detection

Time-based object appearance logging

Automatic cropping and storage of detected objects

Duplicate detection prevention for clean logs

Structured and readable object-time mapping

Efficient frame processing for smooth real-time performance

📊 Practical Applications

Smart surveillance and monitoring systems

Automated activity logging

Retail and workplace analytics

Intelligent video analysis

AI-powered auditing and reporting systems

🚀 Outcome

The system successfully demonstrates how deep learning and computer vision can be combined to build a time-aware object detection solution. It provides reliable object tracking, structured logging, and visual verification, making it suitable for real-world AI-driven monitoring applications.
