from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(
            self.root,
            text="FACE RECOGNITION",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="green"
        )
        title_lbl.place(x=-100, y=0, width=1530, height=45)

        # FIRST IMAGE
        img_top = Image.open(r"C:\Users\KIIT\Downloads\Images\channels4_profile.jpg")
        img_top = img_top.resize((650, 700), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=600, height=630)

        # SECOND IMAGE
        img_bottom = Image.open(r"C:\Users\KIIT\Downloads\Images\AI-face-recognition-3-1024x536.png")
        img_bottom = img_bottom.resize((720, 675), Image.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl2 = Label(self.root, image=self.photoimg_bottom)
        f_lbl2.place(x=600, y=55, width=720, height=630)

        # BUTTON
        b1_1 = Button(
            f_lbl2,
            text="Face Recognition",
            command=self.face_recog,
            cursor="hand2",
            font=("times new roman", 18, "bold"),
            bg="red",
            fg="white"
        )
        b1_1.place(x=270, y=580, width=200, height=40)

    # ==================================
    #         FACE RECOGNITION
    # ==================================

    def face_recog(self):

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)

                id, predict = clf.predict(gray_image[y:y + h, x:x + w])

                # FIXED CONFIDENCE
                confidence = int(100 * (1 - (predict / 400)))

                # DATABASE CONNECTION
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="System@123",
                    database="face_recognizer"
                )
                my_cursor = conn.cursor()

                # FETCH NAME
                my_cursor.execute("SELECT Name FROM student WHERE Std=" + str(id))
                n = my_cursor.fetchone()
                n = "+".join(n) if n else "Unknown"

                # FETCH ROLL
                my_cursor.execute("SELECT Roll FROM student WHERE Std=" + str(id))
                r = my_cursor.fetchone()
                r = "+".join(r) if r else "Unknown"

                # FETCH DEPARTMENT
                my_cursor.execute("SELECT dep FROM student WHERE Std=" + str(id))
                d = my_cursor.fetchone()
                d = "+".join(d) if d else "Unknown"

                # SHOW RESULTS
                if confidence > 50:
                    cv2.putText(img, f"Roll: {r}", (x, y - 55),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name: {n}", (x, y - 30),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Dept: {d}", (x, y - 5),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                else:
                    cv2.putText(img, "Unknown Face", (x, y - 10),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                coord = [x, y, w, h]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (0, 255, 0), "Face", clf)
            return img

        # HAAR CASCADE
        faceCascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        # CLASSIFIER
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        # CAMERA
        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Recognition", img)

            if cv2.waitKey(1) == 13:  # ENTER KEY
                break

        video_cap.release()
        cv2.destroyAllWindows()


# MAIN
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
