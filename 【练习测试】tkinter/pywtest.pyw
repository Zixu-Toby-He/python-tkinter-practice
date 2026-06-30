import tkinter


def button_1():
	global 标签
	标签.config(text = "甲乙丙丁!")

def button_2():
	global 标签
	标签.config(text = "丁丙乙甲!")

窗口=tkinter.Tk()
窗口.title("窗口测试")
窗口.minsize(300, 200)
窗口.maxsize(900, 600)

标签 = tkinter.Label(窗口,text="Hello World")
按钮1 = tkinter.Button(
	窗口,
	text = "请点击 1",
	command = button_1,
	background = "green",
	)
按钮2 = tkinter.Button(
	窗口,
	text = "请点击 2",
	command = button_2,
	#background = "red"  ,
	foreground = "green"
	)
按钮1.pack()
按钮2.pack()



标签.pack()

窗口.mainloop()