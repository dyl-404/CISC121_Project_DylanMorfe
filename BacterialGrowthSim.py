
from tkinter import *
from tkinter import messagebox

window = Tk()

window.title('Bacterial Growth Simulator')
window.iconbitmap('Assets/dish.ico')
window.config(bg='light gray')
window.geometry('420x700')
window.resizable(False, False)

incubate = 0
bacteria = []
species = (StringVar(value="s"))

def instruction():
    messagebox.showinfo("Instruction", "Place bacteria on the petri dish, select how long the colony has then"
                                " see them grow! \n\nChange the amount of nutrients and temperature and see how the bacteria"
                                " react. Be careful these colonies can die and change color.")

def start(elapse):
    # input validation
    try:
        incubate = int(elapse)
        if incubate < 0:
            messagebox.showerror("ERROR", "Please proper time")
            return
    except ValueError:
        messagebox.showerror("ERROR", "Please proper time")
    txtTime.delete(0, END)

    if len(bacteria) == 0 or incubate == 0:
        return
    elif len(bacteria) > 100 or incubate > 600:
        messagebox.showerror("ERROR", "Numbers too large")
        return

    # every tick = one hour
    for tick in range(incubate+1):
        # show time
        lblElapsed.config(text=tick)
        for i in bacteria:
            # get slider values
            temperature = slideTemp.get()
            nutrients = slideNutrient.get()

            # change conditions based on species
            if i[4] == "s":
                idealT = 37
                idealN = 4.5
                dead = "midnight blue"
            else:
                idealT = 15
                idealN = 1.2
                dead = ""

            # get difference from actual to ideal conditions
            dTemp = abs(idealT - temperature)
            dNutrient = abs(idealN - nutrients)

            # bacteria list elements: [x], [y], [id], [rad], [species]
            # if temperature is more than double or 0 or there is 0 nutrients
            if dTemp >= idealT or dNutrient == idealN:
                # bacteria dies
                canvas.itemconfig(i[2], fill=dead)
                bacteria.remove(i)

            # if actual conditions are close to ideal
            if  dTemp <= 2 and dNutrient <= 0.2:
                # bacteria increases by 50%
                i[3] += i[3] / 2
            else:
                # bacteria grows by 1
                i[3] += 1
            # setting max radius of bacteria of 12
            i[3] = min(i[3], 12)
            # (id, x-r, y-r, ...)
            canvas.coords(i[2], i[0]-i[3], i[1]-i[3], i[0]+i[3], i[1]+i[3])
        # animate
        canvas.update()
        canvas.after(500)

def add_bacteria(event):
    global bacteria
    # https://stackoverflow.com/questions/29211794/how-to-bind-a-click-event-to-a-canvas-in-tkinter
    # get coordinates of click
    x = event.x
    y = event.y

    # properties of petri dish
    centerX = 182.5
    centerY = 175
    radius = 165

    # distance of click from center
    dist = ((x - centerX)**2 + (y - centerY)**2)**0.5

    # if the click is outside/at the border of the dish
    if dist <= radius - 5:
        # create bacteria
        if species.get() == "s":
            bactID = canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="salmon2", outline="bisque3")
        else:
            bactID = canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="misty rose", outline="bisque3")
        # record bacteria in list
        bacteria.append([x, y, bactID, 4, species.get()])

def clear():
    # clear all bacteria
    canvas.delete("all")
    bacteria.clear()
    canvas.create_oval(15, 10, 350, 340, outline="light cyan", fill="cornsilk2", width=3)

# create grid
window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)
window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)
window.grid_rowconfigure(2, weight=1)
window.grid_rowconfigure(3, weight=1)
window.grid_rowconfigure(4, weight=1)
window.grid_rowconfigure(5, weight=1)
window.grid_rowconfigure(6, weight=1)
window.grid_rowconfigure(7, weight=1)
window.grid_rowconfigure(8, weight=1)

# title
lblTitle = Label(window, text="Bacterial Growth Simulator", font=("Agency FB", 25), bg="light gray", fg="gray2")
lblTitle.grid(row=0, column=0, columnspan=3, pady=10)

# info
img = PhotoImage(file="Assets/info.png")
img = img.subsample(25,25)
btnInfo = Button(window, image=img, command=instruction, bg="light gray")
btnInfo.grid(row=0, column=2, padx=20, sticky=SE)

# https://tkdocs.com/tutorial/canvas.html
canvas = Canvas(window, width=360, height=350, bg="light gray")
# petri dish
canvas.create_oval(15, 10, 350, 340, outline="light cyan", fill="cornsilk2", width=3)

canvas.grid(row=1, column=0, columnspan=3, rowspan=3, pady=10, sticky=N)
canvas.bind("<Button-1>", add_bacteria)

# start button
btnStart = Button(window, text="Start Simulation", font=("Consolas", 10), fg="gray10", bg="snow2", activebackground="snow4",
                  command=lambda: start(txtTime.get()))
btnStart.grid(row=3, column=0, pady=10, sticky=S)

# time passed
lblTimePass = Label(window, text="Time passed (hrs):", font=("Consolas", 10), bg="light gray", fg="gray10")
lblElapsed = Label(window, font=("Consolas", 10), bg="light gray", fg="gray10")

lblTimePass.grid(row=3, column=1, pady=10, padx=5, sticky=S)
lblElapsed.grid(row=3, column=2, pady=10, padx=5, sticky=SW)

# clear
btnClear = Button(window, text="Clear", font=("Consolas", 10), fg="gray10", bg="snow2", activebackground="snow4", command=clear)
btnClear.grid(row=3, column=2, padx=10, pady=10, sticky=SE)

# bacteria picker
radSalmon = Radiobutton(window, text='Salmonella', value="s", variable=species, fg="gray10", bg="snow2", font=("Consolas", 10),
                       activebackground="snow4")
radBacter = Radiobutton(window, text='Psychrobacter', value="b", variable=species, fg="gray10", bg="snow2", font=("Consolas", 10),
                       activebackground="snow4", width=15)

lblSelect = Label(window, text="Select Bacteria:", font=("Consolas", 11), fg="gray10", bg="light gray")

radSalmon.grid(row=4, column=1, padx=10, sticky=S)
radBacter.grid(row=4, column=2, padx=10, sticky=S)
lblSelect.grid(row=4, column=0, sticky=S)

# duration
lblTime = Label(window, text="Incubation time (hrs):", font=("Consolas  ", 11), bg="light gray", fg="gray10")
txtTime = Entry(window, width=20, font=("Consolas", 10))

lblTime.grid(row=5, column=0, padx=5)
txtTime.grid(row=5, column=1, columnspan=2, pady=10)

# temperature
slideTemp = Scale(window, from_=-20, to=80, length=150, bg="snow2", fg="gray10", orient=HORIZONTAL)
slideTemp.set(23)
lblTemp = Label(window, text="Temperature (℃):", font=("Consolas  ", 11), fg="gray10", bg="light gray")

lblTemp.grid(row=6, column=0)
slideTemp.grid(row=6, column=1, columnspan=2)

# nutrients
slideNutrient = Scale(window, from_=0.0, to=5.0, resolution=0.1, length=150, bg="snow2", fg="gray10", orient=HORIZONTAL)
slideNutrient.set(0.5)
lblNutrients = Label(window, text="Nutrient Level (Agar %):", font=("Consolas  ", 11), fg="gray10", bg="light gray")

lblNutrients.grid(row=7, column=0, padx=5)
slideNutrient.grid(row=7, column=1, columnspan=2)

# welcome message
messagebox.showinfo("Welcome!", "Welcome to Bacterial Growth Simulator! With this simulation you can see a "
                         "bacterial colony grow!")

window.mainloop()
