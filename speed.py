from tkinter import *
import speedtest
import threading

def speedcheck():
    def run_speed():
        try:
            lab_down.config(text="Checking...")
            lab_up.config(text="Checking...")

            sp = speedtest.Speedtest()
            sp.get_best_server()

            down = str(round(sp.download()/(10**6),3))+" Mbps"
            up = str(round(sp.upload()/(10**6),3))+" Mbps"

            lab_down.config(text=down)
            lab_up.config(text=up)

        except Exception as e:
            print("Error:", e)
            lab_down.config(text="Error")
            lab_up.config(text="Error")

    threading.Thread(target=run_speed).start()


sp = Tk()
sp.title(" Internet speed test")
sp.geometry("500x650")


bg_color = "#0f172a"      
text_color = "#f1f5f9"    
accent = "#38bdf8"        
button_color = "#22c55e"  

sp.config(bg=bg_color)

lab= Label(sp,text="Internet speed test",
           font=("Times New Roman",30,"bold"),
           bg=bg_color,fg=text_color)
lab.place(x=60,y=40,height=50,width=380)

lab= Label(sp,text="Download Speed",
           font=("Times New Roman",30,"bold"),
           bg=bg_color,fg=text_color)
lab.place(x=60,y=130,height=50,width=380)

lab_down= Label(sp,text="00",
                font=("Times New Roman",30,"bold"),
                bg=bg_color,fg=accent)   
lab_down.place(x=60,y=200,height=50,width=380)

lab= Label(sp,text="Upload speed",
           font=("Times New Roman",30,"bold"),
           bg=bg_color,fg=text_color)
lab.place(x=60,y=290,height=50,width=380)

lab_up= Label(sp,text="00",
              font=("Times New Roman",30,"bold"),
              bg=bg_color,fg=accent)   
lab_up.place(x=60,y=360,height=50,width=380)

button= Button(sp,text="Check Speed",
               font=("Times New Roman",30,"bold"),
               relief=RAISED,
               bg=button_color,fg="white",
               activebackground="#16a34a",
               command=speedcheck)
button.place(x=60,y=460,height=50,width=380)

sp.mainloop()