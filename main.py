from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from Student import Student
from train import Train
from face_recognition import Face_Recognition

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        #first image
        img = Image.open(r"C:\Users\KIIT\Downloads\Images\stanford_university-wallpaper-1280x800.jpg")
        img = img.resize((500, 130), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)
        
        # Second image
        img1 = Image.open(r"C:\Users\KIIT\Downloads\Images\1_LJa3uwoVHFQ-ojw5JgF3nw.png")
        img1 = img1.resize((500, 130), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)
        
        #Third image
        img2 = Image.open(r"C:\Users\KIIT\Downloads\Images\mqdefault.jpg")
        img2 = img2.resize((500, 130), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=500, height=130)
        
        
        #Background Image
        img3 = Image.open(r"C:\Users\KIIT\Downloads\Images\woman-and-night-butterfly-zkc6jf3dziqd5on4.jpg")
        img3 = img3.resize((1530, 710), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)
        
        title_lbl=Label(bg_img,text="Face Recognition Attendance System",font=("times new roman",35,"bold"),bg="white",fg="red")
        title_lbl.place(x=-100,y=0,width=1530,height=45)
        
        #Student button
        img4 = Image.open(r"C:\Users\KIIT\Downloads\Images\71Jwt-t5VpL._UF350,350_QL80_.jpg")
        img4 = img4.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg4 = ImageTk.PhotoImage(img4)
        
        b1=Button(bg_img,image=self.photoimg4,command=self.Student_details,cursor="hand2")
        b1.place(x=100,y=100,width=220,height=180)
        
        b1_1=Button(bg_img,text="Student Details",command=self.Student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=100,y=250,width=220,height=40)
        
        #Detect face button
        img5 = Image.open(r"C:\Users\KIIT\Downloads\Images\Difference-Between-Face-Detection-and-Face-Recognition-1.png")
        img5 = img5.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg5 = ImageTk.PhotoImage(img5)
        
        b1=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=400,y=100,width=220,height=180)
        
        b1_1=Button(bg_img,text="Face Detector",command=self.face_data,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=400,y=250,width=220,height=40)
        
        #Attendance face button
        img6 = Image.open(r"C:\Users\KIIT\Downloads\Images\330X200_attendance-0-1724310164.png")
        img6 = img6.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg6 = ImageTk.PhotoImage(img6)
        
        b1=Button(bg_img,image=self.photoimg6,cursor="hand2")
        b1.place(x=700,y=100,width=220,height=180)
        
        b1_1=Button(bg_img,text="Attendance",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=700,y=250,width=220,height=40)
        
        #HelpDesk button
        img7 = Image.open(r"C:\Users\KIIT\Downloads\Images\360_F_257557561_4acZpU82Sh35MMpMS1fLcH0QvtbX1t5w.jpg")
        img7 = img7.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg7 = ImageTk.PhotoImage(img7)
        
        b1=Button(bg_img,image=self.photoimg7,cursor="hand2")
        b1.place(x=1000,y=100,width=220,height=180)
        
        b1_1=Button(bg_img,text="HelpDesk",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1000,y=250,width=220,height=40)
        
        #Train Face button
        img8 = Image.open(r"C:\Users\KIIT\Downloads\Images\Blog_Handwriting-Datasets-to-Train-ML-models.jpg")
        img8 = img8.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg8 = ImageTk.PhotoImage(img8)
        
        b1=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b1.place(x=100,y=350,width=220,height=180)
        
        b1_1=Button(bg_img,text="Train Data",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=100,y=500,width=220,height=40)
        
        #Photos button
        img9 = Image.open(r"C:\Users\KIIT\Downloads\Images\pexels-mike-468229-1181809.jpg")
        img9 = img9.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg9 = ImageTk.PhotoImage(img9)
        
        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img,)
        b1.place(x=400,y=350,width=220,height=180)
        
        b1_1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=400,y=500,width=220,height=40)
        
        
        #Developer button
        img10 = Image.open(r"C:\Users\KIIT\Downloads\Images\360_F_335348056_yY8QyHP966KePjyutnns1Puwt2bnngZc.jpg")
        img10 = img10.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg10 = ImageTk.PhotoImage(img10)
        
        b1=Button(bg_img,image=self.photoimg10,cursor="hand2")
        b1.place(x=700,y=350,width=220,height=180)
        
        b1_1=Button(bg_img,text="Developer",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=700,y=500,width=220,height=40)
        
        #Exit button
        img11 = Image.open(r"C:\Users\KIIT\Downloads\Images\photo-1636146950751-3e5dc5fe1273.jpeg")
        img11 = img11.resize((220, 220), Image.LANCZOS)  # Use LANCZOS instead of ANTIALIAS
        self.photoimg11 = ImageTk.PhotoImage(img11)
        
        b1=Button(bg_img,image=self.photoimg11,cursor="hand2")
        b1.place(x=1000,y=350,width=220,height=180)
        
        b1_1=Button(bg_img,text="Exit",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1000,y=500,width=220,height=40)
        
    def open_img(self):
        os.startfile("data")



        #=======Function Buttons============
        
    def Student_details(self):
            self.new_window = Toplevel(self.root)
            self.app = Student(self.new_window)
            
   
    def Face_Detector(self):
        print("Face Detector button clicked")

            
    def train_data(self):
            self.new_window = Toplevel(self.root)
            self.app = Train(self.new_window) 
            
    def face_data(self):
            self.new_window = Toplevel(self.root)
            self.app = Face_Recognition(self.new_window)                
            
            
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
