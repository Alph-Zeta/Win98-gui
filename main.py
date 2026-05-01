#click --> OS --> Tcl --> Tk --> mainloop (event-driven) 
 
import tkinter as tk
from tkinter import *
from PIL import Image , ImageTk

gray = "#D4D0C8"
blue = "#000080"
font1 = ("Fixedsys" , 12)


def pop():
    popup = tk.Toplevel()
    popup.config(bg = gray)
    popup.geometry("350x250")
    label_pop = tk.Label(popup , bg = blue,
                         fg ="white",
                         text = "POPUP",
                         font = ("Fixedsys" , 16))
    label_pop.pack(fill = "x"  , ipady  = 4)
    frame_pop = tk.Frame(popup , 
                         bg = gray,
                         bd = 2,
                         relief = "sunken",
                         width = 300,
                         height = 160)
    frame_pop.pack(pady = (15,7))

    btn_pop = tk.Button(popup , bg = gray,
                        text = "Cancel" , 
                        relief = "raised" , 
                        bd = 4,
                        width = 10,
                        font = ("Fixedsys" , 16),
                        command = popup.destroy)
    btn_pop.pack(pady = 3)

    popup.mainloop()




root = tk.Tk()
root.geometry("350x550")
root.resizable(False , False)
root.config(bg = gray)

frame = tk.Frame(root , bg = gray , 
                 relief = "raised",
                 bd = 5
                 )

frame.pack(expand = True , fill = "both" , padx = 5  ,pady = 5)

btn_frame = tk.Frame(frame , bg = gray)
btn_frame.pack(side=  "bottom")

icon  = Image.open("win_01.png")
icon = icon.resize((30,30) ,Image.Resampling.LANCZOS )
icon = ImageTk.PhotoImage(icon)
label = tk.Label(frame , bg =blue,
                 fg = "white",
                 compound = "left",
                 anchor = "w",
                 font = ("Fixedsys" , 14),
                 image = icon,
                 text = "Windows",
                 relief = "sunken",
                 padx = 5,
                 bd = 1,
                 )
label.pack(fill = "x")


entry = tk.Entry(frame , bg = "white",
                 fg = "black",
                 relief = "sunken",
                 text = "Enter text...",
                 bd = 4,
                 font = ("Fixedsys" , 12) ,
                 width = 30
                 )

entry.pack(pady = 20 , ipady = 2)

entry_text = "Enter text..."

def add_entry_text():
    entry.delete(0 , tk.END)
    entry.insert(0 ,entry_text)
    entry.config(fg = "#a9a9a9")

def remove_entry_text(event):
    if entry.get() == entry_text:
        entry.delete(0,tk.END)
        entry.config(fg = "black")


def restore_entry_text(event):
    if not entry.get():
        add_entry_text()


def remove_focus(event):
    if event.widget != entry:
        root.focus()


add_entry_text()


entry.bind("<FocusIn>" , remove_entry_text)
entry.bind("<FocusOut>" , restore_entry_text)

root.bind("<Button-1>" , remove_focus)

scaler = tk.Scale(frame ,
                  bg = gray,
                  fg = blue,
                  length = 245,
                  orient = "horizontal",
                  troughcolor = gray,
                  highlightthickness = 0,
                  font = ("Fixedsys" , 12),
                  )

scaler.set(50)
scaler.pack(pady  = (0,5))

box_frame = tk.Frame(frame , bg = gray)
box_frame.pack(pady = 5)



radio_box = tk.LabelFrame(box_frame,
                     bg = gray,
                     text  = "Ratio box",
                     font = ("Fixedsys" , 10),
                     relief = "groove",
                     bd = 4,
                     labelanchor = "nw",
                     )
radio_box.pack(side ="left",padx = 10)

radio_var = tk.StringVar(value = "1")

rb1 = tk.Radiobutton(radio_box,
                     text = "option1",
                     fg = "black",   
                     bg = gray,
                     variable = radio_var,
                     value = "1",
                     font = font1,
                     anchor = "w")


rb1.pack(anchor = "w" , padx = 10 , pady =2)
 
rb2 = tk.Radiobutton(radio_box,
                     text = "option2",
                     fg = "black",   
                     bg = gray,
                     variable = radio_var,
                     value = "2",
                     font = font1,
                     anchor = "w")


rb2.pack(anchor = "w" , pady =2 , padx= 10)
  
select_box = tk.LabelFrame(box_frame,
                     bg = gray,
                     text  = "Toggle box",
                     font = ("Fixedsys" , 10),
                     relief = "groove",
                     bd = 4,
                     labelanchor = "nw",
                     )
select_box.pack(side ="right",padx = 10)

sel_var1 = tk.IntVar()
sel_var2 = tk.IntVar()


sb1 = tk.Checkbutton(select_box,
                     text = "option1",
                     fg = "black",   
                     bg = gray,
                     variable = sel_var1,
                     font = font1,
                     anchor = "w")


sb1.pack(anchor = "w" , pady =2 , padx= 10)
 
sb2 = tk.Checkbutton(select_box,
                     text = "option2",
                     fg = "black",   
                     bg = gray,
                     variable = sel_var2,
                     font = font1,
                     anchor = "w")


sb2.pack(anchor = "w" , pady =2 , padx= 10)
 
text_frame = tk.Frame(frame , 
                      bg = gray,
                      )
text_frame.pack(fill ="both" , padx = 10 , pady = 5)
scrollbar = tk.Scrollbar(text_frame ,
                         bg = gray,
                         relief = "raised", 
                         bd =3)
scrollbar.pack(side = "right" , fill = "y" , padx = ( 0 , 20))


text_box = tk.Text(text_frame,
                   width =30,
                   height = 7,
                   yscrollcommand = scrollbar.set,
                   font = font1,
                   relief = "sunken",
                   bd =3,
                   wrap = "word")


text_box.pack(padx =(20 , 0))


scrollbar.config(command = text_box.yview)

sep_bar = tk.Frame(frame , bg = "#808080",
                   height = 2,
                   width = 270)
sep_bar.pack(padx = 10 , pady = 10)

download_box = tk.LabelFrame(frame ,
                             bg = gray,
                             text = "Progress",
                             font = font1,
                             width = 30,
                             relief = "flat" , 
                             bd = 3)

download_box.pack( pady = (0,10))

canvas  = tk.Canvas(download_box , 
                    width = 252 , 
                    height = 20,
                    bg = gray,
                    highlightthickness = 0)
canvas.pack(padx = 10 , pady = 10)

#  0 --> 100 

max_value = 100
value = 0


def draw():
   canvas.delete("all") 

   canvas.create_rectangle(0,0,300 , 20 , outline = "black")
   canvas.create_line(1,1 , 298 , 1 , fill = "#808080")
   canvas.create_line(1,1 , 1 , 18, fill = "#808080")
   canvas.create_line(1,18 , 298, 18, fill = "white")
   canvas.create_line(298,1 , 298 , 18, fill = "white")

   seg_w = 10
   gap = 2
   usable = 252
   total = usable // (seg_w + gap)
   filled = int((value / max_value)  * total)

   x = 2
   for _ in range(filled):
       canvas.create_rectangle(x , 2 , x + seg_w , 18 , fill = blue , width = 0)
       x += seg_w + gap 

       canvas.create_text(125 , 10,
                          text = f"{value}%",
                          fill = "white",
                          font = font1)
        


def update():
    global value
    if value <= max_value:
        draw()
        value +=1 
        root.after(50 , update)

def start_download():
    global value 
    value = 0
    update()


top_frame = tk.Frame(btn_frame , bg = gray)
top_frame.pack(pady = (5,5))

btn  = tk.Button(top_frame  , 
                 bg = gray , 
                 width = 12,
                 relief = "raised",
                 bd = 3,
                 font = font1,
                 command = pop,
                 text = "Okay")
btn.pack(side = "left"  , padx = 20)

btn1  = tk.Button(top_frame  , 
                 bg = gray , 
                 width = 12,
                 relief = "raised",
                 bd = 3,
                 font = font1,
                  command = root.destroy,
                 text = "Cancel")
btn1.pack(side = "right"  , padx = 20)

btn2  = tk.Button(btn_frame  , 
                 command  = start_download,
                 bg = gray , 
                 width = 31,
                 relief = "raised",
                 bd = 3,
                 font = font1,
                 text = "Download")
btn2.pack( pady = (0,5))




tk.mainloop()






























