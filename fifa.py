import tkinter as tk
window=tk.Tk()
window.title("Fifa forum on who u think wins")
window.geometry("500x500")
window.config(bg="gray")
def worldcup():
    t=team.get()
    p=player.get()
    wc=f"Favorite Player: {p} "
    wc26=f"Favorite Team {t}"
    with open("info.txt","w") as file:
        file.write(f"{wc}\n")
        file.write(wc26)
tk.Label(window,text="Fifa:World Cup 2 0 2 6 Forum",bg="grey",fg="white",font=("Arial",40)).pack(pady=20)
tk.Label(window,text="Which player on spain or argentina do you like the most?",bg="gray",fg="white",font=("Arial",20)).pack()
player=tk.Entry(window,width=20)
player.pack()
tk.Label(window,text="which team do you want to win either spain or argentina?").pack()
team=tk.Entry(window,width=20)
team.pack()
sumbit=tk.Button(window,text="Sumbit",command=worldcup)
sumbit.pack()
window.mainloop()