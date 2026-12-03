from __future__ import annotations
import threading
import sys
import re
import os
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, font as tkfont

from galua import Field, find_irreducible, parse_poly, poly_text, poly_mul, poly_add, poly_sub, divmod_poly
from table_view import FieldTable

BG="#EEF3FA"; NAVY="#102449"; BLUE="#275EB4"; CYAN="#A7DCCF"; INK="#172A49"; MUTED="#657791"; WHITE="#FFFFFF"; LINE="#D4DFEE"

def pretty_math(text):
 return re.sub(r"\^(-?\d+)",lambda match:match.group(1).translate(str.maketrans("-0123456789","⁻⁰¹²³⁴⁵⁶⁷⁸⁹")),text)

def guide_path():
 """Read the guide bundled with the application, without making a user copy."""
 return Path(__file__).resolve().parent/"oquv_qollanma.md"


class App(tk.Tk):
 def __init__(self):
  super().__init__(); self.title("Galua Lab | Chekli maydonlar kalkulyatori"); self.geometry("1240x820"); self.minsize(1020,700); self.configure(bg=BG)
  try:
   root=Path(getattr(sys,"_MEIPASS",Path(__file__).resolve().parent))
   self.iconbitmap(str(root/"app.ico"))
  except tk.TclError:pass
  self.field=None; self._style(); self._build(); self.create_field()
 def _style(self):
  st=ttk.Style(self); st.theme_use("clam"); st.configure("TNotebook",background=BG,borderwidth=0); st.configure("TNotebook.Tab",padding=(16,10),font=("Segoe UI",10,"bold"),background="#E9EFF7",foreground=INK); st.map("TNotebook.Tab",background=[("selected",WHITE)],foreground=[("selected",BLUE)])
  st.layout("Hidden.TNotebook.Tab", []); st.configure("Hidden.TNotebook",background=BG,borderwidth=0)
  st.configure("TCombobox",fieldbackground=WHITE,background="#EAF1FA",foreground=INK,arrowcolor=NAVY,bordercolor="#C5D4E7",lightcolor=WHITE,darkcolor=WHITE,padding=4)
  st.map("TCombobox",fieldbackground=[("readonly",WHITE)],selectbackground=[("readonly",WHITE)],selectforeground=[("readonly",INK)])
  st.layout("Soft.Vertical.TScrollbar", [("Vertical.Scrollbar.trough", {"sticky":"ns", "children":[("Vertical.Scrollbar.thumb", {"expand":"1", "sticky":"nswe"})]})])
  st.configure("Soft.Vertical.TScrollbar",background="#B7C8DC",troughcolor="#F2F6FB",borderwidth=0,arrowsize=0,width=9)
  st.map("Soft.Vertical.TScrollbar",background=[("active","#8EA9C8")])
  st.configure("Treeview",font=("Segoe UI",11),rowheight=36,background=WHITE,fieldbackground=WHITE,foreground=INK);st.configure("Treeview.Heading",font=("Segoe UI",10,"bold"),background="#EAF0F8",foreground=NAVY)
 def _build(self):
  shell=tk.Frame(self,bg=BG);shell.pack(fill="both",expand=True)
  self.sidebar=tk.Frame(shell,bg=NAVY,width=255);self.sidebar.pack(side="left",fill="y");self.sidebar.pack_propagate(False)
  brand=tk.Frame(self.sidebar,bg=NAVY);brand.pack(fill="x",padx=20,pady=(22,20))
  tk.Label(brand,text="◈",font=("Segoe UI Symbol",20),bg=NAVY,fg=WHITE).pack(side="left")
  tk.Label(brand,text="GALUA LAB",font=("Segoe UI",16,"bold"),bg=NAVY,fg=WHITE).pack(side="left",padx=10)
  self.nb=ttk.Notebook(shell,style="Hidden.TNotebook");self.nb.pack(side="left",fill="both",expand=True,padx=18,pady=14)
  self.home=tk.Frame(self.nb,bg=WHITE);self.calc=tk.Frame(self.nb,bg=WHITE);self.explore=tk.Frame(self.nb,bg=WHITE);self.learn=tk.Frame(self.nb,bg=WHITE)
  for page in (self.home,self.calc,self.explore,self.learn):self.nb.add(page)
  self.nav=[]
  for index,label in enumerate(("⌂   Bosh sahifa","▦   Kalkulyator","▤   Jadvallar","▧   O‘quv qo‘llanma")):
   button=tk.Button(self.sidebar,text=label,command=lambda i=index:self._navigate(i),bg=NAVY,fg=WHITE,activebackground="#244C82",activeforeground=WHITE,relief="flat",font=("Segoe UI",11,"bold"),anchor="w",cursor="hand2",padx=14,pady=8)
   button.pack(fill="x",padx=12,pady=2);self.nav.append(button)
  tk.Frame(self.sidebar,bg="#476388",height=1).pack(fill="x",padx=20,pady=16)
  tk.Label(self.sidebar,text="Maydon sozlamalari",font=("Segoe UI",12,"bold"),fg=WHITE,bg=NAVY).pack(anchor="w",padx=20,pady=(0,5))
  self.pv=tk.StringVar(value="2");self.nv=tk.StringVar(value="3");self.mv=tk.StringVar(value="x^3 + x + 1")
  self._field_input("Tub son p",self.pv);self._field_input("Daraja n",self.nv);self._field_input("Modul polinomi m(x)",self.mv)
  self.auto=tk.Button(self.sidebar,text="Polinom yaratish",command=self.auto_mod,bg="#3977CE",fg=WHITE,activebackground=BLUE,activeforeground=WHITE,relief="flat",font=("Segoe UI",10,"bold"),cursor="hand2",pady=8);self.auto.pack(fill="x",padx=18,pady=(8,5))
  tk.Button(self.sidebar,text="Maydonni tekshirish",command=self.create_field,bg="#203B64",fg=WHITE,activebackground="#305681",activeforeground=WHITE,relief="flat",font=("Segoe UI",10,"bold"),cursor="hand2",pady=6).pack(fill="x",padx=18)
  self.field_badge=tk.Label(self.sidebar,text="",font=("Segoe UI",10),fg=CYAN,bg=NAVY,justify="left",wraplength=210);self.field_badge.pack(anchor="w",padx=20,pady=(14,3))
  self.status=tk.Label(self.sidebar,text="",font=("Segoe UI",9,"bold"),fg="#72E4CD",bg=NAVY,wraplength=210);self.status.pack(anchor="w",padx=20,pady=4)
  self._dashboard();self._calculator();self._explorer();self._learning();self._navigate(1)
 def _navigate(self,index):
  self.nb.select(index)
  for i,button in enumerate(self.nav):button.configure(bg="#2D578F" if i==index else NAVY)
 def _dashboard(self):
  hero=tk.Frame(self.home,bg="#EEF3FF");hero.pack(fill="x",padx=24,pady=(24,18))
  tk.Label(hero,text="GALUA MAYDONLARI  /  LABORATORIYA",bg="#EEF3FF",fg=BLUE,font=("Segoe UI",9,"bold")).pack(anchor="w",padx=24,pady=(20,8))
  tk.Label(hero,text="Nazariyadan natijagacha.",bg="#EEF3FF",fg=NAVY,font=("Segoe UI",23,"bold")).pack(anchor="w",padx=24)
  tk.Label(hero,text="Chekli maydonlarni o‘rganing, amallarni bajaring va har bir yechimni bosqichma-bosqich kuzating.",bg="#EEF3FF",fg=MUTED,font=("Segoe UI",10),wraplength=680,justify="left").pack(anchor="w",padx=24,pady=(8,20))
  self.home_field=tk.Label(self.home,text="",bg=WHITE,fg=NAVY,font=("Segoe UI",12,"bold"),anchor="w");self.home_field.pack(fill="x",padx=25,pady=(2,6))
  tk.Label(self.home,text="CHAP PANELDA MAYDONNI SOZLANG · BO‘LIMNI TANLANG",bg=WHITE,fg=MUTED,font=("Segoe UI",9,"bold")).pack(anchor="w",padx=25,pady=(0,12))
  cards=tk.Frame(self.home,bg=WHITE);cards.pack(fill="x",padx=24)
  for title,body,button,index in [("01  Kalkulyator","Amallar, teskari element va batafsil yechim.","Hisoblashni boshlash  →",1),("02  Jadvallar","Maydon amallari va keltirilmaydigan polinomlar.","Jadvallarni ko‘rish  →",2),("03  Qo‘llanma","Asosiy tushunchalar va ishlangan misollar.","O‘rganishni boshlash  →",3)]:
   card=tk.Frame(cards,bg="#F7F9FD",highlightbackground=LINE,highlightthickness=1);card.pack(side="left",fill="both",expand=True,padx=(0,10),ipady=8)
   tk.Label(card,text=title,bg="#F7F9FD",fg=NAVY,font=("Segoe UI",11,"bold")).pack(anchor="w",padx=14,pady=(12,8))
   tk.Label(card,text=body,bg="#F7F9FD",fg=MUTED,font=("Segoe UI",9),wraplength=190,justify="left",height=3).pack(anchor="w",padx=14)
   tk.Button(card,text=button,command=lambda i=index:self._navigate(i),bg="#F7F9FD",fg=BLUE,activebackground="#E9EFFF",relief="flat",font=("Segoe UI",9,"bold"),cursor="hand2",anchor="w").pack(fill="x",padx=9,pady=(5,10))
  tk.Label(self.home,text="NAMUNA  ·  GF(2³)   /   m(x) = x³ + x + 1",bg=WHITE,fg=MUTED,font=("Segoe UI",9,"bold")).pack(anchor="w",padx=25,pady=(24,6))
  tk.Label(self.home,text="(x² + x + 1) · (x + 1)  =  x",bg=WHITE,fg=BLUE,font=("Segoe UI",15,"bold")).pack(anchor="w",padx=25)
 def _field_input(self,label,var):
  tk.Label(self.sidebar,text=label,font=("Segoe UI",10),fg="#C2D3E9",bg=NAVY).pack(anchor="w",padx=20,pady=(4,2))
  tk.Entry(self.sidebar,textvariable=var,font=("Consolas",11),relief="flat",highlightthickness=1,highlightbackground="#B7CAE1").pack(fill="x",padx=18,pady=(0,4),ipady=5)
 def _card(self,parent,title,subtitle=None):
  tk.Label(parent,text=title,font=("Segoe UI",18,"bold"),fg=NAVY,bg=WHITE).pack(anchor="w",padx=22,pady=(20,2))
  if subtitle:tk.Label(parent,text=subtitle,font=("Segoe UI",10),fg=MUTED,bg=WHITE).pack(anchor="w",padx=22,pady=(0,14))
 def _calculator(self):
  title=tk.Frame(self.calc,bg=WHITE);title.pack(fill="x",padx=22,pady=(20,12))
  tk.Label(title,text="Galua maydoni kalkulyatori",font=("Georgia",20,"bold"),fg=NAVY,bg=WHITE).pack(side="left")
  self.calc_badge=tk.Label(title,text="",font=("Segoe UI",11,"bold"),fg=BLUE,bg="#E5EFFF",padx=12,pady=5);self.calc_badge.pack(side="right")
  form=tk.Frame(self.calc,bg="#F6F9FD",highlightbackground=LINE,highlightthickness=1);form.pack(fill="x",padx=22,pady=(0,12))
  row=tk.Frame(form,bg="#F6F9FD");row.pack(fill="x",padx=14,pady=14)
  for column,weight in ((0,3),(1,4),(2,4)):row.grid_columnconfigure(column,weight=weight,uniform="inputs")
  opbox=tk.Frame(row,bg="#F6F9FD");opbox.grid(row=0,column=0,sticky="nsew",padx=(0,10))
  tk.Label(opbox,text="Amal",font=("Segoe UI",10,"bold"),fg=INK,bg="#F6F9FD").pack(anchor="w",pady=(0,4))
  self.op=tk.StringVar(value="Ko‘paytirish")
  choices=["Qo‘shish","Ayirish","Ko‘paytirish","Bo‘lish","Darajaga oshirish","Teskari element"]
  self.operation=ttk.Combobox(opbox,textvariable=self.op,values=choices,state="readonly",width=12,font=("Segoe UI",11));self.operation.pack(fill="x",ipady=2);self.operation.bind("<<ComboboxSelected>>",self._operation_changed)
  self.a=tk.StringVar(value="x^2 + x + 1");self.b=tk.StringVar(value="x + 1")
  self.a_label,self.a_entry,self.a_hint=self._entry(row,self.a,"A =", "Birinchi element",1)
  self.b_label,self.b_entry,self.b_hint=self._entry(row,self.b,"B =", "Ikkinchi element",2)
  buttonbox=tk.Frame(row,bg=BLUE,height=42);buttonbox.grid(row=0,column=3,sticky="se",padx=(10,0));buttonbox.grid_propagate(False);buttonbox.configure(width=116)
  tk.Button(buttonbox,text="Hisoblash",command=self.calculate,bg=BLUE,fg=WHITE,activebackground="#194D9A",activeforeground=WHITE,relief="flat",font=("Segoe UI",11,"bold"),cursor="hand2").place(relx=0,rely=0,relwidth=1,relheight=1)
  self.answer=tk.Label(self.calc,text="Natija     —",font=("Segoe UI",18,"bold"),fg=NAVY,bg="#DDEBFF",anchor="w",padx=18,pady=12);self.answer.pack(fill="x",padx=22,pady=(0,12))
  body=tk.Frame(self.calc,bg=WHITE);body.pack(fill="both",expand=True,padx=22,pady=(0,18))
  info=tk.Frame(body,bg="#F3F7FC",width=235,highlightbackground=LINE,highlightthickness=1);info.pack(side="right",fill="y",padx=(12,0));info.pack_propagate(False)
  tk.Label(info,text="Maydon ma’lumotlari",font=("Segoe UI",12,"bold"),fg=NAVY,bg="#F3F7FC").pack(anchor="w",padx=14,pady=(14,8))
  self.info_label=tk.Label(info,text="",font=("Segoe UI",11),fg=INK,bg="#F3F7FC",justify="left",wraplength=205);self.info_label.pack(anchor="w",padx=14,pady=8)
  panel=tk.Frame(body,bg="#F8FAFD",highlightbackground=LINE,highlightthickness=1);panel.pack(side="left",fill="both",expand=True)
  tk.Label(panel,text="Yechim bosqichlari",font=("Georgia",14,"bold"),fg=NAVY,bg="#F8FAFD").pack(anchor="w",padx=16,pady=(12,5))
  frame=tk.Frame(panel,bg="#F8FAFD");frame.pack(fill="both",expand=True,padx=12,pady=(0,10))
  self.steps=tk.Text(frame,wrap="word",font=("Segoe UI",11),bg="#F8FAFD",fg=INK,relief="flat",padx=8,pady=8,spacing1=3,spacing3=6)
  self.steps.pack(side="left",fill="both",expand=True)
  self.steps.tag_configure("heading",font=("Segoe UI",12,"bold"),foreground=NAVY,spacing1=8)
  self.steps.tag_configure("formula",font=("Consolas",12),foreground=INK)
  self.steps.tag_configure("result",font=("Segoe UI",12,"bold"),foreground=BLUE)
  sb=ttk.Scrollbar(frame,orient="vertical",command=self.steps.yview,style="Soft.Vertical.TScrollbar");sb.pack(side="right",fill="y");self.steps.configure(yscrollcommand=sb.set,state="disabled");self._wheel_bind(self.steps,lambda d:self.steps.yview_scroll(-d,"units"))
 def _entry(self,row,var,label,hint,column):
  box=tk.Frame(row,bg="#F6F9FD");box.grid(row=0,column=column,sticky="nsew",padx=5)
  note=tk.Label(box,text=hint,font=("Segoe UI",10,"bold"),fg=INK,bg="#F6F9FD",anchor="w");note.pack(fill="x",pady=(0,4))
  line=tk.Frame(box,bg="#F6F9FD");line.pack(fill="x")
  name=tk.Label(line,text=label,font=("Georgia",11,"bold"),fg=NAVY,bg="#F6F9FD");name.pack(side="left",padx=(0,6))
  entry=tk.Entry(line,textvariable=var,font=("Consolas",11),bg=WHITE,fg=INK,disabledbackground="#EBF0F6",disabledforeground=MUTED,relief="flat",highlightthickness=1,highlightbackground="#B9CBE0",highlightcolor=BLUE);entry.pack(side="left",fill="x",expand=True,ipady=7)
  return name,entry,note
 def _operation_changed(self,event=None):
  op=self.op.get();self.b_entry.configure(state="normal")
  self.a_hint.configure(text="Birinchi element")
  self.b_hint.configure(text="Ikkinchi element")
  if op=="Teskari element":
   self.a_hint.configure(text="Teskari topiladigan element");self.b.set("");self.b_entry.configure(state="disabled");self.b_hint.configure(text="Bu amal uchun kerak emas")
  elif op=="Darajaga oshirish":
   self.a_hint.configure(text="Maydon elementi");self.b_hint.configure(text="Butun daraja");self.b.set("3")
  elif not self.b.get() or self.b.get()=="3":self.b.set("x + 1")
  self.answer.configure(text="Natija     —")
  self.steps.configure(state="normal");self.steps.delete("1.0","end");self.steps.configure(state="disabled")
 def _wheel_bind(self,widget,scroll):
  def on_wheel(event):
   units=max(1,round(abs(event.delta)/120))
   scroll(units if event.delta>0 else -units)
   return "break"
  widget.bind("<MouseWheel>",on_wheel,add="+")
 def create_field(self):
  try:
   p=int(self.pv.get());n=int(self.nv.get());m=parse_poly(self.mv.get(),p);self.field=Field(p,n,m)
   self.field_badge.configure(text=f"GF({p}^{n})  =  GF({self.field.q})\n|F| = {self.field.q} ta element\nm(x) = {poly_text(self.field.mod)}",fg=CYAN)
   self.calc_badge.configure(text=pretty_math(f"GF({p}^{n})"))
   self.info_label.configure(text=pretty_math(f"Maydon:  GF({p}^{n})\n\nXarakteristika:  {p}\n\nDaraja:  {n}\n\nModul polinomi:\n{poly_text(self.field.mod)}\n\nElementlar soni:  {self.field.q}"))
   self.home_field.configure(text=f"Faol maydon   GF({p}^{n})  ·  {self.field.q} ta element   ·   m(x) = {poly_text(self.field.mod)}")
   self.status.configure(text="● MAYDON TASDIQLANDI",fg="#72E4CD")
   return True
  except Exception as e:self.field=None;self.field_badge.configure(text="Maydon tasdiqlanmadi",fg="#B74A3B");self.home_field.configure(text="Maydon sozlamalarini tekshiring");self.status.configure(text="● SOZLAMA XATOSI",fg="#FF9D8A");messagebox.showerror("Maydon parametri",str(e));return False
 def auto_mod(self):
  try:
   p=int(self.pv.get());n=int(self.nv.get())
   from galua import is_prime
   if not is_prime(p) or n<1:raise ValueError("p tub son va n musbat bo‘lishi kerak.")
   if n>12 or p**n>200000:raise ValueError("Avtomatik qidiruv uchun p^n ≤ 200 000 va n ≤ 12 bo‘lsin.")
   self.status.configure(text="◌ POLINOM QIDIRILMOQDA…",fg="#FFD166")
   def work():
    try: m=find_irreducible(p,n);text=poly_text(m)
    except Exception as e:text=None;err=str(e)
    self.after(0,lambda:self._auto_done(text,err if text is None else None))
   threading.Thread(target=work,daemon=True).start()
  except Exception as e:messagebox.showerror("Polinom qidiruvi",str(e))
 def _auto_done(self,text,err):
  if err: self.status.configure(text="● TOPILMADI",fg="#FF9D8A");messagebox.showerror("Polinom qidiruvi",err);return
  self.mv.set(text);self.create_field()
 def _value(self,text):return self.field.normalize(parse_poly(text,self.field.p))
 def calculate(self):
  if not self.create_field():return
  f=self.field;op=self.op.get();steps=[]
  try:
   if op in ("Polinom qiymati","Ildizlarni topish"):
    coeff=parse_poly(self.a.get(),f.p);a=f.zero();b=self._value(self.b.get()) if op=="Polinom qiymati" else f.zero()
    steps.append(f"Maydon: GF({f.p}^{f.n}), m(x)={poly_text(f.mod)}. Berilgan polinom: f(x)={poly_text(coeff)}.")
   else:
    a=self._value(self.a.get());b=self._value(self.b.get()) if op not in ("Teskari element","Darajaga oshirish") else f.zero()
    steps.append(f"Maydon: GF({f.p}^{f.n}), m(x)={poly_text(f.mod)}. Elementlar: a={f.elem_text(a)}, b={f.elem_text(b)}.")
   if op=="Qo‘shish":
    r=f.add(a,b);steps += ["Bir xil darajali koeffitsiyentlar p modulida qo‘shiladi.",f"{f.elem_text(a)} + {f.elem_text(b)} = {f.elem_text(r)}.",f"Koeffitsiyent vektori: {a} + {b} = {r}."]
   elif op=="Ayirish":
    r=f.sub(a,b);steps += ["Bir xil darajali koeffitsiyentlar p modulida ayiriladi.",f"{f.elem_text(a)} − {f.elem_text(b)} = {f.elem_text(r)}.",f"Koeffitsiyent vektori: {a} − {b} = {r}."]
   elif op=="Ko‘paytirish":
    r,trace=f.mul_steps(a,b);steps += [f"{i}. {s.title}: {s.detail}" for i,s in enumerate(trace,1)]
   elif op=="Bo‘lish":
    if b==f.zero():raise ZeroDivisionError("Nolga bo‘lish mumkin emas.")
    inv,trace=f.inv_steps(b);steps.append("b⁻¹ ni kengaytirilgan Evklid algoritmi bilan topamiz:")
    steps += [f"   {s.title}: {s.detail}" for s in trace]
    r,mul_trace=f.mul_steps(a,inv)
    steps += [f"Bo‘lish ko‘paytmasi — {s.title.lower()}: {s.detail}" for s in mul_trace]
    steps.append(f"a/b = a·b⁻¹ = {f.elem_text(a)}·{f.elem_text(inv)} = {f.elem_text(r)}.")
   elif op=="Teskari element":
    inv,trace=f.inv_steps(a);r=inv;steps += [f"{s.title}: {s.detail}" for s in trace]
   elif op=="Darajaga oshirish":
    exponent=int(self.b.get())
    if abs(exponent)>100000:raise ValueError("Daraja −100 000…100 000 oralig‘ida bo‘lsin.")
    r,trace=f.pow_steps(a,exponent);steps += [f"{s.title}: {s.detail}" for s in trace]
   elif op=="Polinom qiymati":
    point=b;r,trace=f.eval_poly(coeff,point);steps.append(f"Horner usuli: koeffitsiyentlar yuqori darajadan olinadi. x₀={f.elem_text(point)}.")
    steps += [f"{i}. {s.detail}" for i,s in enumerate(trace,1)]
    steps.append(f"Demak, f({f.elem_text(point)})={f.elem_text(r)}.")
   else:
    if f.q>128:raise ValueError("To‘liq qadamli ildiz qidiruvi uchun q≤128 maydon tanlang.")
    roots=[];checks=[]
    for e in f.elements():
     val,_=f.eval_poly(coeff,e)
     checks.append(f"f({f.elem_text(e)})={f.elem_text(val)}")
     if val==f.zero():roots.append(f.elem_text(e))
    r=None;steps += [f"f(x)={poly_text(coeff)} polinomida barcha {f.q} element Horner usulida tekshirildi.","Tekshiruv qiymatlari: "+"; ".join(checks),"Mezon: natija 0 bo‘lgan element polinomning ildizidir.","Ildizlar: "+(", ".join(roots) if roots else "maydonda ildizi yo‘q")]
   self.answer.configure(text=pretty_math(f"Natija   {f.elem_text(r)}") if r is not None else "Natija   ildizlar ro‘yxati yuqorida",fg=BLUE)
   if r is not None:steps.append(f"Javob: {f.elem_text(r)}  |  koeffitsiyentlar {r}.")
   self.steps.configure(state="normal");self.steps.delete("1.0","end")
   if op in ("Qo‘shish","Ko‘paytirish"):self._visual_steps(f,op,a,b,r)
   elif op=="Teskari element":self._visual_inverse(f,a,r)
   elif op=="Darajaga oshirish":self._visual_power(f,a,exponent,r)
   elif op=="Bo‘lish":
    inverse=f.inv(b)
    self.steps.insert("end",pretty_math(f"({f.elem_text(a)}) ÷ ({f.elem_text(b)}) = ({f.elem_text(a)}) · ({f.elem_text(b)})⁻¹\n"),"formula")
    self.steps.insert("end","Avval maxrajning teskari elementini topamiz.\n")
    self._visual_inverse(f,b,inverse)
    self.steps.insert("end","\nEndi suratni topilgan teskari elementga ko‘paytiramiz.\n","heading")
    self._visual_steps(f,"Ko‘paytirish",a,inverse,r)
   else:self.steps.insert("1.0","\n\n".join(steps))
   self.steps.configure(state="disabled")
  except Exception as e:messagebox.showerror("Hisoblash xatosi",str(e))
 def _visual_inverse(self,f,a,inverse):
  def write(text,tag="formula"):
   self.steps.insert("end",pretty_math(text)+"\n",tag)
  def expression(coefficients,remainders):
   pieces=[]
   for index in sorted(coefficients,reverse=True):
    coefficient=coefficients[index]
    if coefficient!=(0,):
     item=f"({poly_text(remainders[index])})"
     pieces.append(item if coefficient==(1,) else f"({poly_text(coefficient)}) · {item}")
   return " + ".join(pieces) or "0"
  self.steps.insert("end","1   Evklid algoritmi\n","heading")
  self.steps.insert("end",f"Barcha koeffitsiyentlar {f.p} modulida olinadi.\n")
  remainders=[f.mod,tuple(a)];quotients=[]
  while remainders[-1]!=(0,):
   q,r=divmod_poly(remainders[-2],remainders[-1],f.p)
   write(f"({poly_text(remainders[-2])}) = ({poly_text(remainders[-1])}) · ({poly_text(q)}) + ({poly_text(r)})")
   quotients.append(q);remainders.append(r)
  remainders.pop()
  gcd=remainders[-1]
  self.steps.insert("end","2   Qoldiqlarni orqaga qo‘yish\n","heading")
  coefficients={len(remainders)-1:(1,)}
  first=True
  for index in range(len(remainders)-1,1,-1):
   factor=coefficients.pop(index,(0,))
   if factor==(0,):continue
   q=quotients[index-2]
   rest=expression(coefficients,remainders)
   bracket=f"(({poly_text(remainders[index-2])}) − ({poly_text(q)}) · ({poly_text(remainders[index-1])}))"
   substitution=bracket if factor==(1,) else f"({poly_text(factor)}) · {bracket}"
   write((f"{poly_text(gcd)} = " if first else "  = ") + (rest+" + " if rest!="0" else "") + substitution)
   first=False
   left_term=f"({poly_text(remainders[index-2])})" if factor==(1,) else f"({poly_text(factor)}) · ({poly_text(remainders[index-2])})"
   right_term=f"({poly_text(q)}) · ({poly_text(remainders[index-1])})" if factor==(1,) else f"({poly_text(factor)}) · ({poly_text(q)}) · ({poly_text(remainders[index-1])})"
   if factor!=(1,) or rest!="0":write("  = " + (rest+" + " if rest!="0" else "") + left_term+" − "+right_term)
   previous_right=coefficients.get(index-1,(0,))
   product=poly_mul(factor,q,f.p)
   coefficients[index-2]=poly_add(coefficients.get(index-2,(0,)),factor,f.p)
   coefficients[index-1]=poly_sub(previous_right,product,f.p)
   if previous_right!=(0,):
    def grouped(right_coefficient):
     parts=[]
     for j in sorted(set(coefficients)|{index-1},reverse=True):
      if j==index-1:
       parts.append(f"({right_coefficient}) · ({poly_text(remainders[j])})")
      elif coefficients.get(j,(0,))!=(0,):
       c=coefficients[j]
       parts.append(f"({poly_text(remainders[j])})" if c==(1,) else f"({poly_text(c)}) · ({poly_text(remainders[j])})")
     return " + ".join(parts)
    write("  = "+grouped(f"({poly_text(previous_right)}) − ({poly_text(factor)}) · ({poly_text(q)})"))
    if factor!=(1,) and q!=(1,):write("  = "+grouped(f"({poly_text(previous_right)}) − ({poly_text(product)})"))
   write(f"  = {expression(coefficients,remainders)}")
  scale=pow(gcd[0],-1,f.p)
  if scale!=1:
   self.steps.insert("end",f"Oxirgi nol bo‘lmagan qoldiq {gcd[0]}; ikkala tomonni {scale} ga ko‘paytiramiz.\n")
  coefficients={i:poly_mul(value,(scale,),f.p) for i,value in coefficients.items()}
  if scale!=1 or len(remainders)<=2:write(f"1 = {expression(coefficients,remainders)}")
  self.steps.insert("end","3   Teskari element\n","heading")
  raw=coefficients.get(1,(0,))
  write(f"({poly_text(a)})⁻¹ = ({poly_text(raw)}) mod ({poly_text(f.mod)}) = {f.elem_text(inverse)}")
  write(f"Tekshirish: ({poly_text(a)}) · ({f.elem_text(inverse)}) mod ({poly_text(f.mod)}) = 1")
 def _visual_power(self,f,a,exponent,result):
  def write(text,tag="formula"):
   self.steps.insert("end",pretty_math(text)+"\n",tag)
  original=f.elem_text(a)
  self.steps.insert("end","Darajaga oshirish\n","heading")
  write(f"Maydon: GF({f.p}^{f.n}),  m(x) = {poly_text(f.mod)}")
  write(f"Hisoblash: ({original})^{exponent}")
  base=a
  if exponent<0:
   self.steps.insert("end","Manfiy daraja uchun avval elementning teskarisini topamiz.\n")
   base=f.inv(a)
   self._visual_inverse(f,a,base)
   write(f"({original})^{exponent} = ({f.elem_text(base)})^{abs(exponent)}")
  count=abs(exponent)
  if count==0:
   self.steps.insert("end","Nolinchi daraja natijasi 1 deb olinadi.\n")
  elif count==1:
   self.steps.insert("end","Birinchi daraja elementning o‘ziga teng.\n")
  else:
   degrees=[];remaining=count;degree=1 << (count.bit_length()-1)
   while degree:
    if remaining>=degree:degrees.append(degree);remaining-=degree
    degree//=2
   self.steps.insert("end","1   Darajani ajratish\n","heading")
   write(f"{count} = " + " + ".join(map(str,degrees)))
   if len(degrees)>1:
    write(f"({f.elem_text(base)})^{count} = " + " · ".join(f"({f.elem_text(base)})^{degree}" for degree in degrees))
   self.steps.insert("end","2   Kerakli darajalarni topish\n","heading")
   self.steps.insert("end","Har bir yangi daraja avvalgi natijani kvadratga ko‘tarish orqali topiladi.\n")
   detailed=count<=64 and f.n<=8
   powers=[(1,base)]
   while powers[-1][0]*2<=count:
    degree,value=powers[-1];squared=f.mul(value,value)
    write(f"({f.elem_text(base)})^{degree*2} = ({f.elem_text(value)}) · ({f.elem_text(value)})"+("" if detailed else f" = {f.elem_text(squared)}"))
    if detailed:
     self._visual_steps(f,"Ko‘paytirish",value,value,squared,compact=True)
     write(f"({f.elem_text(base)})^{degree*2} = {f.elem_text(squared)}","result")
    powers.append((degree*2,squared))
   values=dict(powers);chosen=[(degree,values[degree]) for degree in degrees]
   if len(chosen)>1:
    self.steps.insert("end","3   Topilgan darajalarni ko‘paytirish\n","heading")
    write(" · ".join(f"({f.elem_text(value)})" for _,value in chosen))
    current=chosen[0][1]
    for _,value in chosen[1:]:
     next_value=f.mul(current,value)
     write(f"({f.elem_text(current)}) · ({f.elem_text(value)}) = {f.elem_text(next_value)}")
     if detailed:self._visual_steps(f,"Ko‘paytirish",current,value,next_value,compact=True)
     current=next_value
  self.steps.insert("end","\nJavob\n","heading")
  write(f"({original})^{exponent} = {f.elem_text(result)}","result")
 def _visual_steps(self,f,op,a,b,result,compact=False):
  def heading(text):self.steps.insert("end",text+"\n","heading")
  def formula(text):self.steps.insert("end",pretty_math(text)+"\n","formula")
  def term(coefficient,degree):
   if degree==0:return str(coefficient)
   return pretty_math(("" if coefficient==1 else str(coefficient)+"·")+("x" if degree==1 else f"x^{degree}"))
  def crossed(text):
   # Keep the term dark and draw the cancellation as a separate red diagonal.
   face=tkfont.Font(font=("Consolas",12))
   width=face.measure(text)+6;height=face.metrics("linespace")+4
   mark=tk.Canvas(self.steps,width=width,height=height,bg="#F8FAFD",highlightthickness=0,bd=0)
   mark.create_text(width/2,height/2,text=text,font=("Consolas",12),fill=INK)
   mark.create_line(2,height-3,width-2,3,fill="#D64949",width=2)
   self._wheel_bind(mark,lambda d:self.steps.yview_scroll(-d,"units"))
   self.steps.window_create("end",window=mark,align="center")
  def expanded(terms):
   # In GF(2), equal terms cancel in pairs. Mark exactly those occurrences.
   remaining={}
   if f.p==2:
    for c,d in terms:
     if c%2:remaining[d]=remaining.get(d,0)+1
    remaining={d:count-count%2 for d,count in remaining.items()}
   if not terms:self.steps.insert("end","0","formula")
   for i,(coefficient,degree) in enumerate(terms):
    if i:self.steps.insert("end"," + ","formula")
    cancel=f.p==2 and coefficient%2==1 and remaining.get(degree,0)>0
    if cancel:remaining[degree]-=1
    if cancel:crossed(term(coefficient,degree))
    else:self.steps.insert("end",term(coefficient,degree),"formula")
   self.steps.insert("end","\n")
  if not compact:
   heading("1   Berilganlar")
   formula(f"GF({f.p}^{f.n}),  m(x) = {poly_text(f.mod)}")
   symbol="+" if op=="Qo‘shish" else "·"
   formula(f"({f.elem_text(a)}) {symbol} ({f.elem_text(b)})")
  if op=="Qo‘shish":
   heading("2   Bir xil darajali hadlarni qo‘shish")
   terms=[(c,i) for element in (a,b) for i,c in reversed(list(enumerate(element))) if c]
   expanded(terms)
   if f.p!=2:
    self.steps.insert("end",f"Bir xil darajali hadlarning koeffitsiyentlarini qo‘shib, {f.p} modulida olamiz.\n")
    for degree in range(f.n-1,-1,-1):
     if a[degree] or b[degree]:formula(f"x^{degree}:  ({a[degree]} + {b[degree]}) mod {f.p} = {result[degree]}")
  else:
   if not compact:heading("2   Har bir hadni ko‘paytirish")
   terms=[]
   grouped=[]
   for i,ac in reversed(list(enumerate(a))):
    if ac:grouped.append(f"({term(ac,i)}) · ({f.elem_text(b)})")
   formula(f"({f.elem_text(a)}) · ({f.elem_text(b)})\n= " + (" + ".join(grouped) or "0"))
   for i,ac in reversed(list(enumerate(a))):
    if not ac:continue
    for j,bc in reversed(list(enumerate(b))):
     if not bc:continue
     terms.append((ac*bc,i+j))
   self.steps.insert("end","= ","formula")
   expanded(terms)
   product=poly_mul(a,b,f.p)
   formula(f"= {poly_text(product)}")
   if len(product)-1>=f.n:
    quotient,remainder=divmod_poly(product,f.mod,f.p)
    if not compact:heading("3   Modulga bo‘lish va qoldiq")
    self.steps.insert("end",f"Modul bo‘yicha qoldiqni topamiz (mod {f.p}):\n")
    formula(f"({poly_text(product)}) = ({poly_text(f.mod)}) · ({poly_text(quotient)}) + ({poly_text(remainder)})")
    self.steps.insert("end",pretty_math(f"Qoldiq: {poly_text(remainder)}\n"),"result")
   elif not compact:self.steps.insert("end","Ko‘paytma darajasi modul darajasidan kichik; bo‘lish kerak emas.\n")
  if not compact:
   heading("Javob")
   self.steps.insert("end",pretty_math(f"{f.elem_text(result)}\n"),"result")
 def _explorer(self):
  header=tk.Frame(self.explore,bg=WHITE);header.pack(fill="x",padx=22,pady=(20,10))
  tk.Label(header,text="Amallar jadvallari",font=("Georgia",20,"bold"),fg=NAVY,bg=WHITE).pack(anchor="w")
  tk.Label(header,text="Maydon elementlari orasidagi amallarni ko‘ring",font=("Segoe UI",10),fg=MUTED,bg=WHITE).pack(anchor="w",pady=(3,0))
  bar=tk.Frame(self.explore,bg="#F6F9FD",highlightbackground=LINE,highlightthickness=1);bar.pack(fill="x",padx=22,pady=(0,12))
  self.table_field=tk.Label(bar,text="Maydon",font=("Segoe UI",11,"bold"),fg=BLUE,bg="#DFEAFC",padx=12,pady=8);self.table_field.pack(side="left",padx=(12,10),pady=10)
  self.tableop=tk.StringVar(value="Ko‘paytirish jadvali")
  self.table_choice=ttk.Combobox(bar,textvariable=self.tableop,values=["Qo‘shish jadvali","Ko‘paytirish jadvali","Polinom qidiruvi"],state="readonly",width=22,font=("Segoe UI",10));self.table_choice.pack(side="left",ipady=4,padx=(0,8))
  tk.Button(bar,text="Jadval yaratish",command=self.show_table,bg=BLUE,fg=WHITE,activebackground="#194D9A",activeforeground=WHITE,relief="flat",font=("Segoe UI",10,"bold"),padx=14,pady=8,cursor="hand2").pack(side="left",padx=(0,8))
  self.table_status=tk.Label(self.explore,text="Maydon va amalni tanlang.",font=("Segoe UI",10),fg=MUTED,bg=WHITE,anchor="w");self.table_status.pack(fill="x",padx=22,pady=(0,6))
  self.table_view=FieldTable(self.explore,self._table_selected,pretty_math);self.table_view.pack(fill="both",expand=True,padx=22,pady=(0,12))
  bottom=tk.Frame(self.explore,bg="#EFF5FD",highlightbackground=LINE,highlightthickness=1);bottom.pack(fill="x",padx=22,pady=(0,18))
  self.table_detail=tk.Label(bottom,text="Katakni tanlang — amal shu yerda ko‘rsatiladi.",font=("Segoe UI",11,"bold"),fg=NAVY,bg="#EFF5FD",anchor="w",justify="left",padx=16,pady=12);self.table_detail.pack(fill="x")
  self.table_request=0;self.active_table=None
 def _table_selected(self,corner,row,column,value):
  if self.active_table=="Polinom qidiruvi":text=f"{pretty_math(row)}   ·   {value}"
  else:
   symbol="+" if self.active_table=="Qo‘shish jadvali" else "·"
   text=pretty_math(f"({row}) {symbol} ({column}) = {value}")
  self.table_detail.configure(text=text)
 def show_table(self):
  if not self.create_field():return
  f=self.field;selected=self.tableop.get()
  if selected!="Polinom qidiruvi" and f.q>64:
   messagebox.showinfo("Jadval hajmi",f"{f.q}×{f.q} jadval uchun elementlar juda ko‘p. Jadval uchun q ≤ 64 maydon tanlang.")
   return
  self.table_request+=1;request=self.table_request
  self.table_status.configure(text="Jadval tayyorlanmoqda…")
  def work():
   try:
    if selected=="Polinom qidiruvi":
     data=[];p,n=f.p,f.n;limit=min(f.q,500)
     for code in range(limit):
      candidate=f.element(code)+(1,)
      if f.is_irreducible(candidate):data.append((poly_text(candidate),"Keltirilmaydi"))
     cols=("Polinom","Holat");rows=data
     info=f"{len(rows)} ta polinom topildi" + (f" · Birinchi {limit} ta nomzod tekshirildi" if f.q>limit else "")
    else:
     elems=f.elements();symbol="+" if selected=="Qo‘shish jadvali" else "×"
     cols=(symbol,)+tuple(f.elem_text(x) for x in elems);rows=[]
     fn=f.add if selected=="Qo‘shish jadvali" else f.mul
     for a in elems:rows.append((f.elem_text(a),)+tuple(f.elem_text(fn(a,b)) for b in elems))
     info=f"{f.q} × {f.q} jadval  ·  Satr va ustun sarlavhalari surilganda saqlanadi"
    self.after(0,lambda:self._table_ready(request,selected,f,cols,rows,info))
   except Exception as error:
    self.after(0,lambda message=str(error):self._table_error(request,message))
  threading.Thread(target=work,daemon=True).start()
 def _table_ready(self,request,selected,field,cols,rows,info):
  if request!=self.table_request:return
  self.active_table=selected;self.table_field.configure(text=pretty_math(f"GF({field.p}^{field.n})"))
  self.table_status.configure(text=info);self.table_detail.configure(text="Katakni tanlang — amal shu yerda ko‘rsatiladi.")
  self.table_view.set_data(cols,rows)
 def _table_error(self,request,message):
  if request!=self.table_request:return
  self.table_status.configure(text="Jadval yaratilmadi.");messagebox.showerror("Jadval",message)
 def _learning(self):
  header=tk.Frame(self.learn,bg=WHITE);header.pack(fill="x",padx=24,pady=(20,10))
  tk.Label(header,text="O‘quv qo‘llanma",font=("Georgia",20,"bold"),fg=NAVY,bg=WHITE).pack(anchor="w")
  tk.Label(header,text="Galua maydonlarini nazariya va misollar orqali o‘rganing",font=("Segoe UI",10),fg=MUTED,bg=WHITE).pack(anchor="w",pady=(3,0))
  area=tk.Frame(self.learn,bg=WHITE);area.pack(fill="both",expand=True,padx=24,pady=(4,18))
  side=tk.Frame(area,bg="#F6F9FD",width=240,highlightbackground=LINE,highlightthickness=1);side.pack(side="left",fill="y",padx=(0,12));side.pack_propagate(False)
  tk.Label(side,text="MAVZULAR",font=("Segoe UI",10,"bold"),fg=MUTED,bg="#F6F9FD").pack(anchor="w",padx=14,pady=(14,8))
  topics_frame=tk.Frame(side,bg="#F6F9FD");topics_frame.pack(fill="both",expand=True,padx=(8,4))
  self.topic_list=tk.Listbox(topics_frame,font=("Segoe UI",11),bg="#F6F9FD",fg=INK,selectbackground="#D9E8FF",selectforeground="#194D9A",activestyle="none",relief="flat",bd=0,highlightthickness=0,exportselection=False)
  self.topic_list.pack(side="left",fill="both",expand=True)
  topic_scroll=ttk.Scrollbar(topics_frame,orient="vertical",command=self.topic_list.yview,style="Soft.Vertical.TScrollbar");topic_scroll.pack(side="right",fill="y");self.topic_list.configure(yscrollcommand=topic_scroll.set)
  self.topic_list.bind("<<ListboxSelect>>",self._select_lesson)
  panel=tk.Frame(area,bg=WHITE,highlightbackground=LINE,highlightthickness=1);panel.pack(side="left",fill="both",expand=True)
  reader_frame=tk.Frame(panel,bg=WHITE);reader_frame.pack(fill="both",expand=True,padx=(18,5),pady=15)
  self.lesson_text=tk.Text(reader_frame,wrap="word",font=("Segoe UI",11),bg=WHITE,fg=INK,relief="flat",bd=0,padx=8,pady=4,spacing1=2,spacing3=5,cursor="arrow")
  self.lesson_text.pack(side="left",fill="both",expand=True)
  reader_scroll=ttk.Scrollbar(reader_frame,orient="vertical",command=self.lesson_text.yview,style="Soft.Vertical.TScrollbar");reader_scroll.pack(side="right",fill="y");self.lesson_text.configure(yscrollcommand=reader_scroll.set)
  self.lesson_text.tag_configure("title",font=("Georgia",19,"bold"),foreground=NAVY,spacing1=4,spacing3=14)
  self.lesson_text.tag_configure("section",font=("Segoe UI",13,"bold"),foreground=BLUE,spacing1=10,spacing3=5)
  self.lesson_text.tag_configure("body",font=("Segoe UI",11),foreground=INK,spacing3=5)
  self.lesson_text.tag_configure("formula",font=("Consolas",11),foreground=NAVY,lmargin1=12,lmargin2=12,spacing3=2)
  self.lesson_text.tag_configure("bullet",font=("Segoe UI",11),foreground=INK,lmargin1=12,lmargin2=25)
  self.lesson_text.configure(state="disabled")
  self._wheel_bind(self.lesson_text,lambda units:self.lesson_text.yview_scroll(-units,"units"))
  self.lessons=[];self._load_lessons()
 def _load_lessons(self,notify=False):
  path=None
  selected=self.topic_list.curselection()
  previous=self.lessons[selected[0]][0] if selected and selected[0]<len(self.lessons) else None
  try:
   path=guide_path()
   source=path.read_text(encoding="utf-8-sig")
   lessons=[];title=None;lines=[]
   for line in source.splitlines():
    if line.startswith("# "):
     if title is not None:lessons.append((title,lines))
     title=line[2:].strip();lines=[]
     if not title:raise ValueError("Bo‘sh mavzu sarlavhasi bor.")
    elif title is not None:lines.append(line)
    elif line.strip():raise ValueError("Matn birinchi '# Mavzu' sarlavhasidan boshlanishi kerak.")
   if title is not None:lessons.append((title,lines))
   if not lessons:raise ValueError("Kamida bitta '# Mavzu' sarlavhasi kerak.")
  except (OSError,UnicodeError,ValueError) as error:
   if notify:messagebox.showerror("Qo‘llanma fayli",f"Faylni o‘qib bo‘lmadi:\n{path or 'oquv_qollanma.md'}\n\n{error}")
   elif not self.lessons:
    self.lesson_text.configure(state="normal");self.lesson_text.delete("1.0","end");self.lesson_text.insert("end",f"Qo‘llanma faylini ochib bo‘lmadi:\n{path}\n\n{error}","body");self.lesson_text.configure(state="disabled")
   return
  self.lessons=lessons;self.topic_list.delete(0,"end")
  for title,_ in lessons:self.topic_list.insert("end","  "+title)
  chosen=next((i for i,(title,_) in enumerate(lessons) if title==previous),0)
  self.topic_list.selection_set(chosen);self.topic_list.activate(chosen);self.topic_list.see(chosen);self._select_lesson()
 def _select_lesson(self,event=None):
  selection=self.topic_list.curselection()
  if not selection or selection[0]>=len(self.lessons):return
  title,lines=self.lessons[selection[0]]
  reader=self.lesson_text;reader.configure(state="normal");reader.delete("1.0","end");reader.insert("end",title+"\n","title")
  for line in lines:
   if line.startswith("## "):reader.insert("end",line[3:]+"\n","section")
   elif line.startswith("- "):reader.insert("end","•  "+line[2:]+"\n","bullet")
   elif not line.strip():reader.insert("end","\n","body")
   elif re.match(r"^(?:[=(]|[a-zA-Zαβ][^ ]*\s*(?:=|≡|÷)|[0-9]+\s*=)",line):reader.insert("end",line+"\n","formula")
   else:reader.insert("end",line+"\n","body")
  reader.yview_moveto(0);reader.configure(state="disabled")

def _self_test(report_path):
 """Exercise the packaged UI and resources without modifying the real profile."""
 import json
 app=App()
 try:
  app.withdraw();app.update()
  app.a.set("x^2+x+1");app.b.set("x+1");app.op.set("Ko‘paytirish");app.calculate()
  if app.answer.cget("text")!="Natija   x":raise RuntimeError("Kalkulyator tekshiruvi bajarilmadi")
  if len(app.lessons)<1:raise RuntimeError("O‘quv qo‘llanma yuklanmadi")
  report={"result":"ok","answer":app.answer.cget("text"),"lessons":len(app.lessons),"guide":str(guide_path()),"frozen":bool(getattr(sys,"frozen",False))}
  Path(report_path).write_text(json.dumps(report,ensure_ascii=False),encoding="utf-8")
 finally:app.destroy()

if __name__=="__main__":
 if os.name=="nt":
  try:
   import ctypes
   ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("GaluaLab.Desktop")
  except (AttributeError,OSError):pass
 if len(sys.argv)==3 and sys.argv[1]=="--self-test":_self_test(sys.argv[2])
 else:App().mainloop()
