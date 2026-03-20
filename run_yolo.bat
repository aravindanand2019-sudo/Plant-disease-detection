@echo off
            call activate yolov8_custom
            cd C:\Users\aravi\ML
            yolo task=detect mode=predict model=yolov8m_custom(chilli).pt show=True conf=0.5 source=""C:\Users\aravi\Downloads\20240814_170601.jpg""
            pause