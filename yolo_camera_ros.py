#!/usr/bin/env python2
# -*- coding: utf-8 -*-

import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
from ultralytics import YOLO

# Initialiser ROS node
rospy.init_node('yolo_camera_node', anonymous=True)
bridge = CvBridge()

# Charger le modèle YOLO
model = YOLO('/home/sabrine/runs/detect/train12/best.pt')

def callback(msg):
    # Convertir ROS Image -> OpenCV
    frame = bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

    # Détection YOLO
    results = model(frame)
    
    # Afficher les résultats
    frame_with_boxes = results[0].plot()
    cv2.imshow('YOLO Detection', frame_with_boxes)
    cv2.waitKey(1)

# S'abonner au topic de la caméra
rospy.Subscriber("/my_camera/image_raw", Image, callback)

rospy.spin()
cv2.destroyAllWindows()

