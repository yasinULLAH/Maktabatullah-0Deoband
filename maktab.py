from tkinter import *
from tkinter import filedialog as filedialog
import re
import webbrowser
import os
def select_folder():
	global dirCheck
	dirCheck.clear()
	dirCheck["custom"] = filedialog.askdirectory(parent=master,initialdir=os.getcwd(),title='تلاش کیلئے کوئی فولڈر منتحب کریں')

def show_entry_fields():
	global dirCheck
	global cnt
	global pdfLoc
	pdfLoc = "file://"+pdfLoc
	cnt = 0
	file2 = open("تلاش شدہ.htm","w",encoding='utf-8')
	inpat = e2.get()
	str3 = inpat
	inpat = re.sub("(\d)(\?)(\d*)", ".{\g<1>,\g<3>}",inpat)
	inpat = re.sub("۔", ".{0,}",inpat)
	inpat = re.sub("\?", ".{0,}",inpat)
	inpat = re.sub("(.):(.)", "[\g<1>\g<2>]",inpat)
	inpat = re.sub("،", ".+",inpat)
	inpat = re.sub("'", ".?",inpat)
	inpat = re.sub("ْ", ".",inpat)
	inpat = re.sub("(\S+)؛", "(\g<1>){0,1}",inpat)
	inpat = re.sub("؟", ".{0,3}",inpat)
	inpat = re.sub("(\S+)\/(\S+)", "(\g<1>|\g<2>)",inpat)
	inpat = re.sub("/", "|",inpat)
	inpat = re.sub("ؤ|و", "(و|ؤ)",inpat)
	inpat = re.sub("ك|ک", "(ك|ک)",inpat)
	inpat = re.sub("آ|ا|أ|إ", "(آ|ا|أ|إ)",inpat)
	inpat = re.sub("ء", "",inpat)
	inpat = re.sub("ى|ی|ي", "(ى|ی|ي)",inpat)
	inpat = re.sub("ہ|ھ|ة|ۃ", "(ہ|ھ|ة|ۃ)",inpat)
	inpat = re.sub("ے", "(ے|ی)",inpat)
	inpat = re.sub("\"", ".{0,4}",inpat)
	inpat = re.sub("[ًٌٍََُِِّْٓ]", "",inpat)
	theline = "<link rel=\"stylesheet\" type=\"text/css\" href=\"style.css\"><meta content=\"text/html; charset=utf-8\" http-equiv=\"Content-Type\"><title>{}</title><h1 align='center'>Maktabatullah a maktaba Jibreel search with regex &cnt& </h1>".format(str3)
	if len(dirCheck) <= 0:
			dirCheck["all"] = "تمام"
	for item in dirCheck:
		dirr = dirCheck.get(item)
		if item == "custom":
			dirr = dirCheck["custom"]
		elif item == "all":
			dirr = os.getcwd()
		else:
			dirr = os.getcwd()+"\\"+dirr
		a = os.walk(dirr)
		for root,dir,filenames in a:
			for filename in filenames:
				tFilename = os.path.join(root, filename)
				if tFilename.endswith(".AM") or tFilename.endswith(".html") or tFilename.endswith(".txt"): 
					file = open(tFilename,encoding='utf-8')
					for line in file:
						if "&" in inpat:
							strSpl = inpat.split("&")
							chk = "false"
							for s in strSpl:
								if chk == "true":
									break
								str2 = s.split(" ")
								for s in str2:
									ge = re.compile(s)
									if re.search(ge,line):
										chk = "true"
									else:
										chk = "false"
										break
						else:
							str2 = inpat.split(" ")
							chk = "true"
							for i,s in enumerate(str2):
								if re.search(str2[i],line):
									chk = "true"
								else:
									chk = "false"
									break
						if chk=="true":
							cnt += 1
							line = line.replace("file://D:/soft/MaktabaJibreel/PDF",pdfLoc)
							line = line.replace("<p>","<p dir='auto'>")
							if "</p>\n" in line or "<br>\n" in line or "<br />\n" in line or "<br />\n" in line:
								theline += re.sub("<a","<a target='_blank'",line)
							else:
								theline += re.sub("<a","<a target='_blank'",line)+"<br>"
				else:
					continue
	cnt = str(cnt)
	theline = re.sub("\&cnt\&","({})".format(cnt),theline)
	file2.write(theline)
	webbrowser.open('file://' + os.path.realpath("تلاش شدہ.htm"))
	host1.configure(text="({}) الحمد للہ تلاش مکمل ہوگیا".format(cnt),font=("jameel noori nastaleeq",18))

master = Tk()
dirCheck = dict(ur="ur")
cnt = 0
def func_f():
	try:
		del dirCheck["all"]
	except:
		pass
	if "eng" in dirCheck:
		del dirCheck["eng"]
	else:
		dirCheck["eng"] = "eng"
def func_q():
	try:
		del dirCheck["all"]
	except:
		pass
	if "ur" in dirCheck:
		del dirCheck["ur"]
	else:
		dirCheck["ur"] = "ur"
try:	
	master.iconbitmap(r'Allah.ico')
except:
	pass
master.title("Maktabatullah مکتبۃ اللہ")
pdfLoc = ""
if os.path.isfile("pdfLoc.txt"):
	pdfL = open("pdfLoc.txt","r")
	pdfLoc = pdfL.readline()
	pdfL.close()
else:
	pdfLoc = filedialog.askdirectory(parent=master,initialdir="/",title='مکتبہ جبریل کی  پی ڈی ایف جہاں ہیں وہ فولڈر منتحب کریں')
	if(pdfLoc==""):
		pass
	else:
		pdfL = open("pdfLoc.txt","w")
		pdfL.write(pdfLoc)
		pdfL.close()
frm1 = Frame(master, bd=1, relief='sunken')
frm1.grid(sticky="wens")
lbl = Label(width=20, text="تلاش کے الفاظ داخل کریں",font=("jameel noori nastaleeq",12))
lbl.grid(row=0,column=1,sticky="we")
e2 = Entry(justify="right",font=('Verdana',17))
e2.grid(row=0,column=0,sticky="we")
host1 = Label( text="معلومات",fg="red",font=("jameel noori nastaleeq",18))
host1.grid(row=1,columnspan=2,sticky="we")

Checkbutton(text='Deoband All English',command=func_f).grid(row=2,column=0)
aw = Checkbutton(text='Deoband All Urdu',command=func_q)
aw.grid(row=2,column=1)
aw.select()
Button(text='تلاش کیلئے فولڈر انتحاب کریں - اختیاری', width="30",height="2",font=("jameel noori nastaleeq",12),command=select_folder).grid(column=1,row=4,sticky="we", pady=0)
Button(text='تلاش شروع کریں', width="30",height="2",font=("jameel noori nastaleeq",12),command=show_entry_fields).grid(column=0,row=4,sticky="we", pady=0)
master.grid_columnconfigure(0,weight=1)
master.grid_columnconfigure(1,weight=1)
e2.focus_set()
mainloop( )