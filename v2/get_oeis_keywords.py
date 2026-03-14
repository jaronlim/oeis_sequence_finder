from bs4 import BeautifulSoup
from tqdm import tqdm
from utils import *

def unpack_file(file_path):
    arr = []
    with open(file=file_path, mode="r", encoding="utf-8") as file:
        for line in file:
            arr.append(line)
    return arr[4:]

def is_inc_and_nonn(arr) -> bool:
    oldel = -1 # first must be greater than -1 (=0) and every term must increase.
    for el in arr:
        if el < oldel:
            return False
        oldel = el
    return True

def get_id(string):
    return string[:7]

print("GETTING KEYWORDS FROM OEIS...")
names = unpack_file(r"OEIS Tracking\src\names.txt")
data = unpack_file(r"OEIS Tracking\src\stripped.txt")

seq_ids = []

names_index = 0
for line in tqdm(data, desc="compiling candidates..."):
    id = get_id(line)
    while(names_index < len(names) - 1 and get_id(names[names_index]) != id):
        names_index += 1
    seq = sequence(names[names_index], line)
    if is_inc_and_nonn(seq.data):
        seq_ids.append(seq.id)

print(f"{len(seq_ids)} candidates")

for i in tqdm(range(182937, len(seq_ids)), desc="getting keywords (+182937/225080)"):
    # oeis keywords
    page = requests.get(f"https://oeis.org/{seq_ids[i]}").content
    soup = BeautifulSoup(page, 'html.parser')
    keywords_div = soup.find('div', class_='Seq SeqK')
    all_keywords = [span.get_text() for span in keywords_div.find_all('span')]
    
    # Open the file in append mode
    with open(r"OEIS Tracking/v2/output_data/example.txt", "a") as file:
        # Append the text to the file
        file.write("\n" + f"{seq_ids[i]} {str(all_keywords)}")