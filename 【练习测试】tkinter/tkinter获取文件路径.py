import os

import tkinter
import tkinter.filedialog

#根窗口 = tkinter.Tk(screenName="窗口名称", baseName="base name", className = "Tk")

def 获取文件路径(上级窗口: tkinter.Tk | None = None):
	# 创建隐藏的根窗口（tkinter对话框需要根窗口上下文）
	需要创建上级窗口 = (上级窗口 == None)
	if 需要创建上级窗口:
		上级窗口 = tkinter.Tk()
		上级窗口.withdraw()  # 隐藏主窗口

	# 弹出文件选择对话框
	文件路径 = tkinter.filedialog.askopenfilenames(
		title="请选择文件"
	)

	# 销毁根窗口（防止内存泄漏）
	if 需要创建上级窗口:
		上级窗口.destroy()

	return 文件路径

# 双边滤波
# 单应变换


print(repr(获取文件路径()))

os.system("pause")
