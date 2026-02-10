import tkinter as seeyah

window = seeyah.Tk()

window.title("Cea's Identifiable Information")
window.geometry("600x600")
window.resizable(True, True)
window.configure(bg = "light pink", cursor = "dotbox")

label = seeyah.Label(window, text = "🩷 Asawa ni He Yu's Information 🩷", font = ("Lucida Handwriting", 30, "bold"), 
                     fg = "light pink", bg = "white", pady = 5)
label.pack(anchor = "center") 

label = seeyah.Label(window, text = "\n🌼 Full Name: Clea Jana P. Cuerdo", font = ("Helvetica", 30, "bold"), 
                     fg = "white", bg = "light pink")
label.pack(anchor = "w")
label = seeyah.Label(window, text = "\n🐼 Age: 18 years young", font = ("Helvetica", 30, "bold"), 
                     fg = "white", bg = "light pink")
label.pack(anchor = "w")
label = seeyah.Label(window, text = "\n🏠 Course & Section: BSIT - 1B", font = ("Helvetica", 30, "bold"), 
                     fg = "white", bg = "light pink")
label.pack(anchor = "w")
label = seeyah.Label(window, text = "\n📅 Birthday: June 25, 2007", font = ("Helvetica", 30, "bold"), 
                     fg = "white", bg = "light pink")
label.pack(anchor = "w")
label = seeyah.Label(window, text = "\n👀 Personal Motto/Quote: Kung hindi si He Yu, huwag na lang!", font = ("Helvetica", 30, "bold"), 
                     fg = "white", bg = "light pink")


label.pack(anchor = "w")
window.mainloop()
