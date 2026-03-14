import tkinter as tk
import tkinter.scrolledtext as tkscrolled

CONST_KEYWORDS = ["base","core","full","hard","hear","look","more","nice","word","math", "geom"]
CUSTOM_CONST_WORD_CNT = 2
NUM_KEYWORDS = ["strt"]

# math words for "math" keyword. see function "is_mathy()"
MATH_WORDS = ["add", "multiply", "sum", "product", "divisor"]
# geomentry words for "geom" keyword. see function "is_geometric()"
GEOM_WORDS = ["triang", "square", "pentagon", "hexagon", "septagon", "octagon", "nonagon", "decagon", "octogon", "dodecagon", "shape", "trapazoid", "paralellogram", "quadrilateral", "tetrahedron", "cube", "pyramid", "sphere", "octahedron", "dodecahedron", "icosahedron", "cuboid", "prism", "edge", "vertex"]


class sequence:
    def __init__(self, name_string, data_line, kwrd_line):
        # get name and id
        self.id = name_string[:7]
        self.name = str(name_string[8:])
        # get sequence data
        line = data_line[9:-2]
        arr = []
        digit = ""
        i = 0
        while(i < len(line)):
            if(line[i] == ','):
                arr.append(int(digit))
                digit = ""
            else:
                digit += line[i]
            i += 1
        self.data = arr
        # get keywords
        line = kwrd_line [9:]
        kwrd = ""
        self.kwrds_list = []
        on_kwrd = False
        i = 0
        while line[i] != "]":
            if line[i] == "'":
                if on_kwrd:
                    self.kwrds_list.append(kwrd)
                    on_kwrd = False
                else:
                    kwrd = ""
                    on_kwrd = True
            elif on_kwrd:
                kwrd += line[i]
            i += 1


    def set_const_keywords(self):
        # oeis keywords were obtained in the __init__
        # page = requests.get(f"https://oeis.org/{self.id}").content
        # soup = BeautifulSoup(page, 'html.parser')
        # keywords_div = soup.find("div", class_="Seq SeqK")
        # all_keywords = [span.get_text() for span in keywords_div.find_all("span")]
        self.const_keywords = [0 for _ in CONST_KEYWORDS]
        for i in range(len(CONST_KEYWORDS) - CUSTOM_CONST_WORD_CNT):
            if CONST_KEYWORDS[i] in self.kwrds_list:
                self.const_keywords[i] = 1
        # custom keywords
        #math
        self.const_keywords[9] = self.is_mathy()
        #geom
        self.const_keywords[10] = self.is_geometric()
    
    def set_num_keywords(self, number):
        self.num_keywords = [0 for _ in NUM_KEYWORDS]
        # strt
        if self.data[0] == number:
            self.num_keywords[0] = 1
        
    def data_matches_filter(self, const_filter, num_filter, number):
        # check oeis keywords
        for i in range(len(CONST_KEYWORDS)):
            if const_filter[i] == 1 and self.const_keywords[i] == 0:
                return False
            if const_filter[i] == -1 and self.const_keywords[i] == 1:
                return False
        # check custom keywords
        for i in range(len(NUM_KEYWORDS)):
            if num_filter[i] == 1 and self.num_keywords[i] == 0:
                return False
            if num_filter[i] == -1 and self.const_keywords[i] == 1:
                return False
        # all previous checks did not flag, return True
        return True
    

    def __str__(self):
        keywords_str = ""
        for i in range(len(CONST_KEYWORDS)):
            if self.const_keywords[i] == 1:
                keywords_str = keywords_str + CONST_KEYWORDS[i] + " "
        for i in range(len(NUM_KEYWORDS)):
            if self.num_keywords[i] == 1:
                keywords_str = keywords_str + NUM_KEYWORDS[i] + " "
        if keywords_str == "":
            keywords_str = "-none-"
        return f"          {self.id}:  oeis.org/{self.id}  --> {self.name}{self.data}\nkeywords={self.kwrds_list}\n\n"
    

    def is_mathy(self) -> bool:
        mathy_word_cnt = 0
        for mathy_word in MATH_WORDS:
            if mathy_word in self.name.lower():
                mathy_word_cnt += 1
        if mathy_word_cnt >= 1:
            return True
        return False

    def is_geometric(self) -> bool:
        geom_word_cnt = 0
        for geom_word in GEOM_WORDS:
            if geom_word in self.name.lower():
                geom_word_cnt += 1
        if geom_word_cnt >= 1:
            return True
        return False

class results_window:
    def __init__(self, number, sequences, sparsity):
        WIDTH = 100
        HEIGHT = 30
        self.num = number
        self.sequences = sequences
        self.window = tk.Tk()
        self.window.title(f"Integer Info: {number} | Sparsity: {sparsity}")
        self.text_box = tkscrolled.ScrolledText(self.window, width=WIDTH, height=HEIGHT, wrap='word')
        self.text_box.grid(row=1,column=0,columnspan=12,pady=2, sticky='nsew')

        self.base = tk.Button(self.window, width=5,height=1,text="base",command=self.base_but, bg="thistle3")
        self.core = tk.Button(self.window, width=5,height=1,text="core",command=self.core_but, bg="thistle3")
        self.full = tk.Button(self.window, width=5,height=1,text="full",command=self.full_but, bg="thistle3")
        self.hard = tk.Button(self.window, width=5,height=1,text="hard",command=self.hard_but, bg="thistle3")
        self.hear = tk.Button(self.window, width=5,height=1,text="hear",command=self.hear_but, bg="thistle3")
        self.look = tk.Button(self.window, width=5,height=1,text="look",command=self.look_but, bg="thistle3")
        self.more = tk.Button(self.window, width=5,height=1,text="more",command=self.more_but, bg="thistle3")
        self.nice = tk.Button(self.window, width=5,height=1,text="nice",command=self.nice_but, bg="thistle3")
        self.word = tk.Button(self.window, width=5,height=1,text="word",command=self.word_but, bg="thistle3")
        self.math = tk.Button(self.window, width=5,height=1,text="math",command=self.math_but, bg="thistle3")
        self.geom = tk.Button(self.window, width=5,height=1,text="geom",command=self.geom_but, bg="thistle3")
        self.strt = tk.Button(self.window, width=5,height=1,text="strt",command=self.strt_but, bg="thistle3")

        self.base.grid(row=0,column=0)
        self.core.grid(row=0,column=1)
        self.full.grid(row=0,column=2)
        self.hard.grid(row=0,column=3)
        self.hear.grid(row=0,column=4)
        self.look.grid(row=0,column=5)
        self.more.grid(row=0,column=6)
        self.nice.grid(row=0,column=7)
        self.word.grid(row=0,column=8)
        self.math.grid(row=0,column=9)
        self.geom.grid(row=0,column=10)
        self.strt.grid(row=0,column=11)

        self.apply = tk.Button(self.window, width=6,height=1,padx=2,text="apply",command=self.display, bg="white")
        self.apply.grid(row=0,column=12)


        # -1 is exclude, 0 is ignore, 1 is include

        # const filter
        self.base_activity = 0
        self.core_activity = 0
        self.full_activity = 0
        self.hard_activity = 0
        self.hear_activity = 0
        self.look_activity = 0
        self.more_activity = 0
        self.nice_activity = 0
        self.word_activity = 0
        self.math_activity = 0
        self.geom_activity = 0
        self.const_filter = [0,0,0,0,0,0,0,0,0]
        # num filter
        self.strt_activity = 0

        self.display()


    def base_but(self):
        self.base_activity += 1
        if self.base_activity > 1:
            self.base_activity = -1
            self.base.config(bg="coral3")
        elif self.base_activity == 0:
            self.base.config(bg="thistle3")
        else:
            self.base.config(bg="PaleGreen3")
    def core_but(self):
        self.core_activity += 1
        if self.core_activity > 1:
            self.core_activity = -1
            self.core.config(bg="coral3")
        elif self.core_activity == 0:
            self.core.config(bg="thistle3")
        else:
            self.core.config(bg="PaleGreen3")
    def full_but(self):
        self.full_activity += 1
        if self.full_activity > 1:
            self.full_activity = -1
            self.full.config(bg="coral3")
        elif self.full_activity == 0:
            self.full.config(bg="thistle3")
        else:
            self.full.config(bg="PaleGreen3")
    def hard_but(self):
        self.hard_activity += 1
        if self.hard_activity > 1:
            self.hard_activity = -1
            self.hard.config(bg="coral3")
        elif self.hard_activity == 0:
            self.hard.config(bg="thistle3")
        else:
            self.hard.config(bg="PaleGreen3")
    def hear_but(self):
        self.hear_activity += 1
        if self.hear_activity > 1:
            self.hear_activity = -1
            self.hear.config(bg="coral3")
        elif self.hear_activity == 0:
            self.hear.config(bg="thistle3")
        else:
            self.hear.config(bg="PaleGreen3")
    def look_but(self):
        self.look_activity += 1
        if self.look_activity > 1:
            self.look_activity = -1
            self.look.config(bg="coral3")
        elif self.look_activity == 0:
            self.look.config(bg="thistle3")
        else:
            self.look.config(bg="PaleGreen3")
    def more_but(self):
        self.more_activity += 1
        if self.more_activity > 1:
            self.more_activity = -1
            self.more.config(bg="coral3")
        elif self.more_activity == 0:
            self.more.config(bg="thistle3")
        else:
            self.more.config(bg="PaleGreen3")
    def nice_but(self):
        self.nice_activity += 1
        if self.nice_activity > 1:
            self.nice_activity = -1
            self.nice.config(bg="coral3")
        elif self.nice_activity == 0:
            self.nice.config(bg="thistle3")
        else:
            self.nice.config(bg="PaleGreen3")
    def word_but(self):
        self.word_activity += 1
        if self.word_activity > 1:
            self.word_activity = -1
            self.word.config(bg="coral3")
        elif self.word_activity == 0:
            self.word.config(bg="thistle3")
        else:
            self.word.config(bg="PaleGreen3")
    def strt_but(self):
        self.strt_activity += 1
        if self.strt_activity > 1:
            self.strt_activity = 0
            self.strt.config(bg="thistle3")
        else:
            self.strt.config(bg="PaleGreen3")
    def math_but(self):
        self.math_activity += 1
        if self.math_activity > 1:
            self.math_activity = -1
            self.math.config(bg="coral3")
        elif self.math_activity == 0:
            self.math.config(bg="thistle3")
        else:
            self.math.config(bg="PaleGreen3")
    def geom_but(self):
        self.geom_activity += 1
        if self.geom_activity > 1:
            self.geom_activity = -1
            self.geom.config(bg="coral3")
        elif self.geom_activity == 0:
            self.geom.config(bg="thistle3")
        else:
            self.geom.config(bg="PaleGreen3")



    def display(self):
        self.const_filter = [self.base_activity, self.core_activity, self.full_activity, self.hard_activity, self.hear_activity, self.look_activity, self.more_activity, self.nice_activity, self.word_activity, self.math_activity, self.geom_activity]
        self.num_filter = [self.strt_activity]
        txt = ''
        for seq in self.sequences:
            if seq.data_matches_filter(self.const_filter, self.num_filter, self.num):
                txt = txt + str(seq)
        self.text_box.delete(1.0, tk.END)
        self.text_box.insert(1.0, txt)
        self.text_box.update()

