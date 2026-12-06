from tkinter import*
from tkinter import ttk

root = Tk()
root.title("шкала Мооса")
root.geometry("450x450")
root.resizable(False, False)

frame = Frame(root, bg="#5c3119")
frame.pack(side="top", fill="x", ipady=10, ipadx=5)

lbl = Label(frame, text="Шкала твёрдости Мооса", font=("Arial", 19), bg="#5c3119", fg="#ffffff")
lbl.pack(side="top")

lbl1 = Label(frame, text="Минерал", font=("Arial", 15), fg="#FFFFFF", bg="#5c3119")
lbl1.pack(side="left", anchor="nw", pady=10)

lbl2 = Label(frame, text="Твёрдость", font=("Arial", 15), fg="#FFFFFF", bg="#5c3119")
lbl2.pack(side="right", anchor="ne", pady=10)

f = Frame(root)
f.pack(side="top", fill="x", anchor="nw")

lbl3 = htmlLabel(f, text="Алмаз", font=("Arial", 15))
lbl3.pack(side="left", fill="x", pady=2)

lbl4 = Label(f, text="10", font=("Arial", 15))
lbl4.pack(side="right", pady=2)

f1 = Frame(root)
f1.pack(side="top", fill="x", anchor="nw")

lbl5 = Label(f1, text="Корунд", font=("Arial", 15))
lbl5.pack(side="left", pady=2)

lbl6 = Label(f1, text="9", font=("Arial", 15))
lbl6.pack(side="right", pady=2)

f3 = Frame(root)
f3.pack(side="top", fill="x", anchor="nw")

lbl7 = Label(f3, text="Топаз", font=("Arial", 15))
lbl7.pack(side="left", pady=2)

lbl8 = Label(f3, text="8", font=("Arial", 15))
lbl8.pack(side="right", pady=2)

f2 = Frame(root)
f2.pack(side="top", fill="x")

lbl9 = Label(f2, text="Кварц", font=("Arial", 15))
lbl9.pack(side="left", pady=2)

lbl10 = Label(f2, text="7", font=("Arial", 15))
lbl10.pack(side="right", pady=2)

f4 = Frame(root)
f4.pack(side="top", fill="x")

lb = Label(f4, text="Ортоклаз", font=("Arial", 15))
lb.pack(side="left", pady=2)

lb1 = Label(f4, text="6", font=("Arial", 15))
lb1.pack(side="right", pady=2)

fr5 = Frame(root)
fr5.pack(side="top", fill="x")

lb0 = Label(fr5, text="Апатит", font=("Arial", 15))
lb0.pack(side="left", pady=2)

lb2 = Label(fr5, text="5", font=("Arial", 15))
lb2.pack(side="right", pady=2)

f6 = Frame(root)
f6.pack(side="top", fill="x")

lb3 = Label(f6, text="Флюорит", font=("Arial", 15))
lb3.pack(side="left", pady=2)

lb4 = Label(f6, text="4", font=("Arial", 15))
lb4.pack(side="right", pady=2)

fp = Frame(root)
fp.pack(side="top", fill="x")

l = Label(fp, text="Кальцит", font=("Arial", 15))
l.pack(side="left", pady=2)

l1 = Label(fp, text="3", font=("Arial", 15))
l1.pack(side="right", pady=2)

fp1 = Frame(root)
fp1.pack(side="top", fill="x")

l2 = Label(fp1, text="Гипс", font=("Arial", 15))
l2.pack(side="left", pady=2)

l3 = Label(fp1, text="2", font=("Arial", 15))
l3.pack(side="right", pady=2)

fp2 = Frame(root)
fp2.pack(side="top", fill="x")

lb4 = Label(fp2, text="Тальк", font=("Arial", 15))
lb4.pack(side="left", padx=2)

lb5 = Label(fp2, text="1", font=("Arial", 15))
lb5.pack(side="right", pady=2)

root.mainloop()