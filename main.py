from tkinter import Listbox
import ttkbootstrap as ttk
import json

def create_task(event):
    task = entry_task.get()
    if task:
        to_do.insert("end", task)
        entry_task.delete(0, "end")
    save_task()

def move_task(event, source_list, target_list=None):
    selected = source_list.curselection()
    if selected:
        task = source_list.get(selected)
        source_list.delete(selected)
        if target_list:
            target_list.insert("end", task)
    save_task()

def save_task():
    to_do_st = to_do.get(first=0, last="end")
    in_progress_st = in_progress.get(first=0, last="end")
    done_st = done.get(first=0, last="end")
    tasks = {"to_do": to_do_st, "in_progress": in_progress_st, "done": done_st}
    with open("save.json", "w", encoding="utf-8") as json_file:
        json.dump(tasks, json_file, ensure_ascii = False, indent= 4)


def load_task():
    with open("save.json", "r", encoding="utf-8") as json_file:
        load_json = json.load(json_file)
    to_do_sts = load_json["to_do"]
    in_progress_sts = load_json["in_progress"]
    done_sts = load_json["done"]

    for st in to_do_sts:
        to_do.insert("end", st)
    for st in in_progress_sts:
        in_progress.insert("end", st)
    for st in done_sts:
        done.insert("end", st)



root = ttk.Window(themename="superhero")
root.title("Kanaban Board")
root.resizable(1, 1)
root.configure(padx=20, pady=20)

to_do = Listbox(root, height=10, width=30)
to_do.grid(column=0, row=1, sticky="we", padx=5, pady=5)
label_to_do = ttk.Label(text="TO DO")
label_to_do.grid(column=0, row=0)

in_progress = Listbox(root, height=10, width=30)
in_progress.grid(column=1, row=1, sticky="we", padx=5, pady=5)
label_in_progress = ttk.Label(text="IN PROGRESS")
label_in_progress.grid(column=1, row=0)

done = Listbox(root, height=10, width=30)
done.grid(column=2, row=1, sticky="we", padx=5, pady=5)
label_done = ttk.Label(text="DONE")
label_done.grid(column=2, row=0)

add_button = ttk.Button(root, text="add", style="info",width=10)
add_button.grid(column=2,row=2)

label_add_task = ttk.Label(text="ADD TASK:")
label_add_task.grid(column=0, row=2, sticky="e")

entry_task = ttk.Entry()
entry_task.grid(column=1, row=2)

add_button.bind("<Button-1>", create_task)
entry_task.bind("<Return>", create_task)

to_do.bind("<Double-Button-1>", lambda e: move_task(e, to_do,in_progress))
in_progress.bind("<Double-Button-1>", lambda e: move_task(e, in_progress,done))
done.bind("<Double-Button-1>", lambda e: move_task(e, done ))

load_task()
root.mainloop()
