import tkinter as tk
import tkinter.scrolledtext as tkscrolled
from utils import *
from math import fabs
from tqdm import tqdm


MAX_DATA = 372260

def unpack_file(file_path):
    arr = []
    with open(file=file_path, mode="r", encoding="utf-8") as file:
        for line in file:
            arr.append(line)
    return arr[4:]

def is_inc_and_nonn(arr) -> bool:
    oldel = -1 # first must be greater than -1 (=0) and every term must increase.
    for el in arr:
        if el <= oldel:
            return False
        oldel = el
    return True

def is_sparsely_populated(arr, num, factor, acceptable_instances) -> bool:
# returns true if there are fewer than acceptable_instances numbers (excluding the num itself) included in the range (num*factor, num/factor)
    count = -1 # preemptively subtract one because the number itself will be within the acceptalbe range.
    for el in arr:
        if el > num*factor and el < num/factor:
            count += 1
    return count < acceptable_instances

def get_id(string):
    return string[:7]

sequence_windows = []

print("fetching data...")
names = unpack_file(r"src\names.txt")
data = unpack_file(r"src\stripped.txt")
kwrds = unpack_file(r"src\keywords.txt")

sequences = []

names_index = 0
data_index = 0
for kwrds_line in tqdm(kwrds, desc="loading sequences..."):
    id = get_id(kwrds_line)
    while(names_index < len(names) and get_id(names[names_index]) != id):
        names_index += 1
    while(data_index < len(data) and get_id(data[data_index]) != id):
        data_index += 1
    seq = sequence(names[names_index], data[data_index], kwrds_line)
    sequences.append(seq)

cancel_flag = False

def get_sequences():

    global cancel_flag
    cancel_flag = False
    full_results_str = ''
    entered = num_entry.get()
    sparsity = sparsity_entry.get()
    sparsity = float(sparsity)
    population_in_sparsity_range = 2
    master.focus()
    num_entry.delete(0, tk.END)
    if(len(entered) == 0):
        return
    entered = int(entered)
    # find sequences with specified number
    sequences_with_num = []
    for seq in sequences:
        if is_inc_and_nonn(seq.data) and is_sparsely_populated(seq.data, entered, sparsity, population_in_sparsity_range) and entered in seq.data:
            sequences_with_num.append(seq)
    # print result then get keywords
    print(f"{len(sequences_with_num)} results.")
    iterate_seqs = tqdm(sequences_with_num, desc="getting keywords")
    for s in iterate_seqs:
        s.set_const_keywords()
        s.set_num_keywords(entered)
        full_results_str = full_results_str + str(s)
        progress_txt.config(text=f"{(100 * iterate_seqs.n / iterate_seqs.total):.2f}%   |   {iterate_seqs.n}/{iterate_seqs.total}")
        progress_txt.update()
        
        if cancel_flag:
            break
    progress_txt.config(text="")
    progress_txt.update()
    num_entry.focus()
    cancel_but.grid_forget()
    num_but.grid(row=3, column=0, padx=50, pady=20, columnspan=2)
    if not cancel_flag:
        sequence_windows.append(results_window(entered, sequences_with_num, sparsity))
    

def cancel():
    global cancel_flag
    cancel_flag = True

master = tk.Tk()
master.title("OEIS Integer Finder")

num_label = tk.Label(master, text="Number")
num_entry = tk.Entry(master, width=10)
sparsity_label = tk.Label(master, text="Sparsity\nfactor")
sparsity_entry = tk.Entry(master, width=10)
sparsity_entry.insert(0, "0.6")

progress_txt = tk.Label(master)
num_but = tk.Button(master, text="Get Sequences", width=20, padx=20, command=get_sequences)

num_label.grid(row=0, column=0, padx=16)
num_entry.grid(row=1, column=0, padx=16, pady=20)
sparsity_label.grid(row=0, column=1, padx=16)
sparsity_entry.grid(row=1, column=1, padx=16, pady=20)

progress_txt.grid(row=2, column=0, columnspan=2)
num_but.grid(row=3, column=0, padx=50, pady=20, columnspan=2)

cancel_but = tk.Button(master, text="Terminate", width=20, padx=20, command=cancel)

num_entry.focus()   

tk.mainloop()