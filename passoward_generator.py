from tkinter import *
import random
import json
window = Tk()
window.geometry("600x400")
window.minsize(1000, 600)

window.title("PASSWORD MANAGER")
window.grid_columnconfigure(0,weight=2) 
window.grid_columnconfigure(1,weight=1)  
window.grid_columnconfigure(2,weight=0)  
window.grid_columnconfigure(3,weight=1)  
window.grid_columnconfigure(4,weight=2)  

window.grid_rowconfigure(0, weight=2)
window.grid_rowconfigure(1, weight=1)     
window.grid_rowconfigure(2, weight=0)     
window.grid_rowconfigure(3, weight=1)
window.grid_rowconfigure(4, weight=2)

label=Label(window,text="website:", font=("Arial", 14))
label.grid(column=0,row=2)

label2=Label(window,text="email:",font=("Arial",14))
label2.grid(column=0,row=3)

label3=Label(window,text="password:",font=("Arial",14))
label3.grid(column=0,row=4)

entry=Entry(window,width=30,font=("Arial", 14))
entry.grid(column=1,row=2)

entry1=Entry(window,width=30,font=("Arial",14))
entry1.grid(column=1,row=3)

entry2=Entry(window,width=30,font=("Arial",14))
entry2.grid(column=1,row=4)

def pass_word():
    list1=["a","b","c","j","i"]
    list2=" "
    for i in range(1,10):
        list2=list2+random.choice(list1)
    entry2.insert(0, list2)
def Add_details():
    entry_name=entry.get()
    entry1_name=entry1.get()
    entry2_name=entry2.get()
    new_data={entry_name:{"email":entry1_name,"password":entry2_name}}
    try:
        with open("data.json","r") as data_file:
            data=json.load(data_file)
    except FileNotFoundError:
        with open("data.json","w") as data_file:
            json.dump(new_data,data_file,indent=4)
    else:
        data.update(new_data)
        with open("data.json","w") as data_file:
            json.dump(data,data_file,indent=4)
    
def search_action():
    entry_name=entry.get()
    with open("data.json","r") as data_file:
        data=json.load(data_file)
    for key,value in data.items():
        if key==entry_name:
            window_2=Tk()
            window_2.geometry("300x200")
            window_2.minsize(500,300)
            label_5=Label(window_2,text=f"{entry_name} your search was right",font=("Arial",14))
            label_5.pack()
    if key!=entry_name:
        window_2=Tk()
        window_2.geometry("300x200")
        window_2.minsize(500,300)
        label_5=Label(window_2,text=f"{entry_name} not found ",font=("Arial",14))
        label_5.pack()
button2=Button(window,text="Add",font=("Arial",14),command=Add_details)
button2.grid(column=1,row=5)

button=Button(window,text="search",padx=20,pady=10,command=search_action )
button.grid(column=2,row=2)

button1=Button(window,text="password_generator",padx=20,pady=10,command=pass_word)
button1.grid(column=2,row=4)
window.mainloop()