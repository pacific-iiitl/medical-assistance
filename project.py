from tkinter import *
from tkinter import messagebox
from sqlite3 import *
import re
class Mygui:
    def __init__(s):
        s.con=connect("mydata.db")
        try:
            s.cu=s.con.cursor()
            s.cu.execute("create table user(name varchar(50),password varchar(20),email varchar(100))")
            s.con.commit()
        except:
            pass
        s.login()
    def login(s):
        s.scr=Tk(className='Login window')
        s.scr.geometry('1200x800+0+0')
        l=Label(s.scr,text="Welcome to Login Page",font=('times',20,'bold'),bg='Black',fg='White')
        l.pack(side=TOP,fill=X)
        f=Frame(s.scr,bg='Grey')
        f.pack(fill=BOTH,expand=12)
        l1=Label(f,text='Username',font=('times',20,'bold'),bg='Grey',fg='purple')
        l1.place(x=200,y=100)
        l2=Label(f,text='Password',font=('times',20,'bold'),bg='grey',fg='purple')
        l2.place(x=200,y=200)
        us=Entry(f,font=('times',20,'bold'),bg='cyan',fg='blue')
        us.place(x=350,y=100)
        ps=Entry(f,show='*',font=('times',20,'bold'),bg='cyan',fg='blue')
        ps.place(x=350,y=200)
        b=Button(f,text='Register',font=('times',20,'bold'),command=lambda:s.register())
        b.place(x=200,y=300)
        b1=Button(f,text='Login',font=('times',20,'bold'),command=lambda :s.logpage(us.get(),ps.get()))
        b1.place(x=400,y=300)
        s.scr.mainloop()
    def register(s):
        s.scr.destroy()
        s.rcr=Tk(className='Registration window')
        s.rcr.geometry('1200x800+0+0')
        w=Label(s.rcr,text="Welcome to Registration Page",font=('times',20,'bold'),bg='Black',fg='White')
        w.pack(side=TOP,fill=X)
        g=Frame(s.rcr,bg='Grey')
        g.pack(fill=BOTH,expand=12)
        w1=Label(g,text='Username',font=('times',20,'bold'),bg='Grey',fg='purple')  #label for username
        w1.place(x=200,y=100)
        w2=Label(g,text='Password',font=('times',20,'bold'),bg='grey',fg='purple')  #label for password
        w2.place(x=200,y=200)
        wus=Entry(g,font=('times',20,'bold'),bg='cyan',fg='blue')       #Entry_user
        wus.place(x=350,y=100)
        wps=Entry(g,show='*',font=('times',20,'bold'),bg='cyan',fg='blue')  #Entry_passwrd
        wps.place(x=350,y=200)
        w3=Label(g,text='Re-Type Password',font=('times',20,'bold'),bg='grey',fg='purple')  #label for re-password
        w3.place(x=200,y=300)
        wrps=Entry(g,show='*',font=('times',20,'bold'),bg='cyan',fg='blue')  #Entry_re-passwrd
        wrps.place(x=350,y=300)
        w4=Label(g,text='E-mail',font=('times',20,'bold'),bg='grey',fg='purple')  #label for email
        w4.place(x=200,y=400)
        wm=Entry(g,font=('times',20,'bold'),bg='cyan',fg='blue')  #Entry_mail
        wm.place(x=350,y=400)
        s.wb=Button(g,text='Submit',font=('times',20,'bold'),command=lambda :s.regpage(wus.get(),wps.get(),wrps.get(),wm.get()))
        s.wb.place(x=200,y=500)        
        s.rcr.mainloop()
        
    def logpage(s,u,p):
        d=s.cu.execute('select count(*) from user where name=%r and password=%r'%(u,p))
        if list(d)[0][0]!=0:
            s.scr.destroy()
            print("logged in")
            s.webscr()
        else:
            messagebox.showinfo("login","Invalid Credentials")
    def regpage(s,u,p,rp,m):
        s.ml,s.pss,s.usp=False,False,False
        def mail(m):
            if re.search(r"\S+@\w+[.]\w{2,3}$",m):
                s.ml=True
                print("Mail Ok")
            else:
                messagebox.showinfo("Registraion","Invalid Email Id Entered!")
                print("Mail ~Ok")
        def passw(p,rp):
            if p==rp:
                s.pss=True
                print("PSS Ok")
            else:
                messagebox.showinfo("Registraion","Passwords do not match!")
                print("PSS ~ok")
        def usps(u,p):
            if u.isspace()!=True and p.isspace()!=True:
                if u==p:
                    messagebox.showinfo("Registraion","Username and password can't be same")
                else:
                    s.usp=True
                    print("USP Ok")
            else:
                messagebox.showinfo("Registraion","Username and password can't be whitespace")
                print("USP ~Ok")
        usps(u,p)
        passw(p,rp)
        mail(m)
        if s.ml and s.pss and s.usp:
            s.enterdb(u,p,m)
        else:
            print("data not entered!")
    def enterdb(s,u,p,m):
        print("Database_Added!")
        s.cu.execute("insert into user values('{}','{}','{}')".format(u,p,m))
        s.con.commit()
        s.rcr.destroy()
        s.login()
    def webscr(s):
        s.wcr=Tk(className='Medical Assistance')
        s.wcr.geometry('1200x800+0+0')
        xl=Label(s.wcr,text="Medical Assistance",font=('times',20,'bold'),bg='Black',fg='White')
        xl.pack(side=TOP,fill=X)
        xf=Frame(s.wcr,bg='Grey')
        xf.pack(fill=BOTH,expand=12)
        xl1=Label(xf,text='Name',font=('times',20,'bold'),bg='Grey',fg='purple')
        xl1.place(x=200,y=100)
        xus=Entry(xf,font=('times',20,'bold'),bg='cyan',fg='blue')
        xus.place(x=350,y=100)
        xb=Button(xf,text='Find',font=('times',20,'bold'),command=lambda:s.store(xus.get()))
        xb.place(x=200,y=300)
        s.wcr.mainloop()
    def store(s,name):
        s.nam=name
        import requests as r
        import bs4 as b
        dt=r.request('get','https://www.1mg.com/search/all?name=%s'%name)
        k=b.BeautifulSoup(dt.text,'html.parser')
        dtl=list()
        for i in k.findAll('div',{'class':'col-md-3 col-sm-4 col-xs-6 style__container___jkjS2'}):
            try:
                dts=r.request('get','https://www.1mg.com'+i.find('a').get('href'))
                s1=b.BeautifulSoup(dts.text,'html.parser')
                dtl.append(s1.find('div',{'class':'ProductDescription__product-description___1PfGf'}).text)   
            except:
                pass
        print(len(dtl))
        if len(dtl):
            s.ppout(dtl)
    def ppout(s,li):
        s.wcr.destroy()
        s.mcr=Tk(className=s.nam.capitalize())
        s.mcr.geometry('1200x800+0+0')
        mxl=Label(s.mcr,text=s.nam.capitalize(),font=('times',20,'bold'),bg='Black',fg='White',cursor='heart')
        mxl.pack(side=TOP,fill=X)
        mf=Frame(s.mcr,bg='grey',cursor='heart')
        mf.pack(fill=BOTH,expand=12)
        s.n=0
        txt=StringVar()
        s.mlab=Text(mf,font=('times',20,'bold'),bg='Grey',fg='purple',cursor='heart')
        s.mlab.insert('1.0',li[0])
        s.mlab.pack(fill=BOTH,expand=12)
        nex=Button(s.mlab,text='Next',font=('times',20,'bold'),command=lambda :forward(li))
        nex.place(x=500,y=500)
        def forward(li):
            s.mlab.delete('1.0',END)
            s.n+=1
            txt=li[s.n]
            if s.n<(len(li)-1):
                s.mlab.insert('1.0',txt)
                print(li[s.n])
            if s.n==(len(li)-1):
                s.mlab.insert(END,'Thank You!')
                nex.destroy()
                fnb=Button(s.mlab,text='Finish',font=('times',20,'bold'),command=lambda:s.mcr.destroy())
                fnb.place(x=500,y=500)
        s.mcr.mainloop()
        
        

        

            
            
Mygui()
            
