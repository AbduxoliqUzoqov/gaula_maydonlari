"""Scrollable finite-field table with fixed headers and cell selection."""
from __future__ import annotations
import tkinter as tk
from tkinter import ttk, font as tkfont


class FieldTable(tk.Frame):
    def __init__(self, parent, on_select, format_text):
        super().__init__(parent, bg="#FFFFFF", highlightbackground="#D4DFEE", highlightthickness=1)
        self.on_select, self.format_text = on_select, format_text
        self.headers, self.rows, self.widths = (), [], []
        self.offset_x = self.offset_y = 0
        self.selected = None
        self.row_height, self.header_height = 42, 46
        self.cell_font = tkfont.Font(family="Segoe UI", size=11)
        self.head_font = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        self.canvas = tk.Canvas(self, bg="#FFFFFF", highlightthickness=0, bd=0, takefocus=1)
        self.vbar = ttk.Scrollbar(self, orient="vertical", command=lambda *args: self._scroll("y", *args), style="Soft.Vertical.TScrollbar")
        self.hbar = ttk.Scrollbar(self, orient="horizontal", command=lambda *args: self._scroll("x", *args))
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.vbar.grid(row=0, column=1, sticky="ns")
        self.hbar.grid(row=1, column=0, sticky="ew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.canvas.bind("<Configure>", lambda event: self._draw())
        self.canvas.bind("<Button-1>", self._click)
        self.canvas.bind("<MouseWheel>", lambda event: self._wheel(event, "y"))
        self.canvas.bind("<Shift-MouseWheel>", lambda event: self._wheel(event, "x"))
        self.canvas.bind("<Button-4>", lambda event: self._scroll("y", "scroll", "-3", "units"))
        self.canvas.bind("<Button-5>", lambda event: self._scroll("y", "scroll", "3", "units"))

    def set_data(self, headers, rows):
        self.headers, self.rows = tuple(headers), list(rows)
        self.offset_x = self.offset_y = 0
        self.selected = None
        self.widths = []
        for i, heading in enumerate(self.headers):
            values = [self.head_font.measure(self.format_text(str(heading)))]
            values.extend(self.cell_font.measure(self.format_text(str(row[i]))) for row in self.rows)
            self.widths.append(max(95, min(260, max(values) + 28)))
        self._draw()

    def _size(self):
        width = max(1, self.canvas.winfo_width())
        height = max(1, self.canvas.winfo_height())
        fixed = self.widths[0] if self.widths else 0
        viewport_x = max(0, width - fixed)
        viewport_y = max(0, height - self.header_height)
        content_x = sum(self.widths[1:])
        content_y = len(self.rows) * self.row_height
        return width, height, fixed, viewport_x, viewport_y, content_x, content_y

    def _scroll(self, axis, action, value, what=None):
        _, _, _, vx, vy, cx, cy = self._size()
        total, visible = (cx, vx) if axis == "x" else (cy, vy)
        old = self.offset_x if axis == "x" else self.offset_y
        if action == "moveto":
            offset = round(float(value) * total)
        elif action == "scroll":
            step = (max(1, visible - 40) if what == "pages" else (50 if axis == "x" else self.row_height))
            offset = old + int(value) * step
        else:
            return
        offset = max(0, min(offset, max(0, total - visible)))
        if axis == "x": self.offset_x = offset
        else: self.offset_y = offset
        self._draw()

    def _wheel(self, event, axis):
        delta = -max(1, round(abs(event.delta) / 120)) if event.delta > 0 else max(1, round(abs(event.delta) / 120))
        self._scroll(axis, "scroll", str(delta * 2), "units")
        return "break"

    def _cell(self, x, y, w, h, text, bg, fg, font, border="#D4DFEE"):
        self.canvas.create_rectangle(x, y, x + w, y + h, fill=bg, outline=border)
        # Ellipsize unusually long labels without hiding other columns.
        text = self.format_text(str(text))
        while len(text) > 1 and font.measure(text) > w - 16:
            text = text[:-2].rstrip("…") + "…"
        self.canvas.create_text(x + w / 2, y + h / 2, text=text, fill=fg, font=font)

    def _draw(self):
        c = self.canvas
        c.delete("all")
        if not self.headers:
            c.create_text(24, 30, text="Maydon va amalni tanlab, jadval yarating.", fill="#71829A", font=self.cell_font, anchor="nw")
            self.hbar.set(0, 1); self.vbar.set(0, 1)
            return
        width, height, fixed, vx, vy, cx, cy = self._size()
        self.offset_x = max(0, min(self.offset_x, max(0, cx-vx)))
        self.offset_y = max(0, min(self.offset_y, max(0, cy-vy)))
        def fractions(offset, visible, total):
            return (0, 1) if total <= 0 or visible >= total else (offset/total, min(1, (offset+visible)/total))
        self.hbar.set(*fractions(self.offset_x, vx, cx)); self.vbar.set(*fractions(self.offset_y, vy, cy))
        x_positions=[]; x=fixed-self.offset_x
        for col in range(1,len(self.headers)):
            x_positions.append((col,x,self.widths[col]));x+=self.widths[col]
        start=max(0,int(self.offset_y//self.row_height))
        stop=min(len(self.rows),int((self.offset_y+vy)//self.row_height)+1)
        selrow,selcol=self.selected if self.selected is not None else (-1,-1)
        for row in range(start,stop):
            y=self.header_height+row*self.row_height-self.offset_y
            for col,x,w in x_positions:
                if x+w<=fixed or x>=width:continue
                bg="#FFFFFF" if row%2==0 else "#F4F7FC"
                if row==selrow or col==selcol:bg="#E3EDFC"
                if row==selrow and col==selcol:bg="#AACBFC"
                self._cell(x,y,w,self.row_height,self.rows[row][col],bg,"#172A49",self.cell_font)
        # Draw fixed strips last so scrolling cells cannot overlap them.
        c.create_rectangle(0,0,fixed,height,fill="#102449",outline="")
        for row in range(start,stop):
            y=self.header_height+row*self.row_height-self.offset_y
            self._cell(0,y,fixed,self.row_height,self.rows[row][0],"#356BC1" if row==selrow else "#102449","#FFFFFF",self.head_font,"#486487")
        c.create_rectangle(0,0,width,self.header_height,fill="#102449",outline="")
        for col,x,w in x_positions:
            if x+w<=fixed or x>=width:continue
            self._cell(x,0,w,self.header_height,self.headers[col],"#356BC1" if col==selcol else "#102449","#FFFFFF",self.head_font,"#486487")
        self._cell(0,0,fixed,self.header_height,self.headers[0],"#102449","#FFFFFF",self.head_font,"#486487")

    def _click(self, event):
        if not self.headers:return
        _,_,fixed,_,_,_,_=self._size()
        if event.x<fixed or event.y<self.header_height:return
        row=int((event.y-self.header_height+self.offset_y)//self.row_height)
        if row<0 or row>=len(self.rows):return
        target=event.x-fixed+self.offset_x
        x=0
        for col,w in enumerate(self.widths[1:],1):
            if x<=target<x+w:
                self.selected=(row,col);self._draw()
                self.on_select(self.headers[0],self.rows[row][0],self.headers[col],self.rows[row][col])
                return
            x+=w
