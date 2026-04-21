print("Program started...")
import tkinter as tk
from tkinter import messagebox, filedialog
from questions import get_question
from analyzer_ml import analyze_answer_ml, get_model_performance
from feedback import generate_feedback
from voice import listen, speak
from resume_parser import extract_text_from_resume, generate_resume_questions
from questions import get_domains

BG = "#1e1e2f"
FG = "#ffffff"
BTN = "#4CAF50"
ACCENT = "#00adb5"

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Interview Coach")
        self.root.geometry("750x600")
        self.root.configure(bg=BG)

        self.resume_text = ""

        tk.Label(root, text="AI Interview Coach", font=("Arial", 20, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=10)

        self.domain = tk.StringVar(value="HR")
        self.domain = tk.StringVar()

        domains = get_domains()

        frame = tk.Frame(root, bg=BG)
        frame.pack()

        for d in domains:
            tk.Radiobutton(
                frame,
                text=d,
                variable=self.domain,
                value=d,
                bg=BG,
                fg=FG,
                selectcolor="#333"
            ).pack(side="left", padx=10)

        self.domain.set(domains[0])

        tk.Button(root, text="Get Question", bg=BTN, fg="white",
                  command=self.get_q).pack(pady=5)

        tk.Button(root, text="Upload Resume", command=self.upload).pack(pady=5)
        self.q_label = tk.Label(root, text="", wraplength=650, bg=BG, fg=FG)
        self.q_label.pack(pady=10)

        self.answer = tk.Text(root, height=6, width=80)
        self.answer.pack()

        tk.Button(root, text="Submit", bg=BTN, fg="white",
                  command=self.submit).pack(pady=10)
        tk.Button(root, text="Next Question", command=self.next_q).pack(pady=5)

        self.result = tk.Label(root, text="", wraplength=650,
                               bg=BG, fg=FG, justify="left")
        self.result.pack()

    def get_q(self):
        if self.resume_text:
            questions = generate_resume_questions(self.resume_text)

            self.resume_questions = questions
            self.current_q_index = 0

            q = self.resume_questions[self.current_q_index]
        else:
            q = get_question(self.domain.get())

        self.q_label.config(text=q)
        self.answer.delete("1.0", tk.END)
        self.result.config(text="")

    def submit(self):
        ans = self.answer.get("1.0", tk.END).strip()
        if not ans:
            messagebox.showwarning("Warning", "Enter answer")
            return

        score, fb = analyze_answer_ml(ans)
        res = generate_feedback(score, fb)
        self.result.config(text=res)

    def upload(self):
        path = filedialog.askopenfilename()
        if path:
            self.resume_text = extract_text_from_resume(path)
            messagebox.showinfo("Success", "Resume loaded")
    
    def next_q(self):
        if hasattr(self, 'resume_questions'):
            self.current_q_index += 1

            if self.current_q_index < len(self.resume_questions):
                q = self.resume_questions[self.current_q_index]
                self.q_label.config(text=q)
                self.answer.delete("1.0", tk.END)
                self.result.config(text="")
            else:
                messagebox.showinfo("Done", "Interview Completed!")

if __name__ == "__main__":
    print("Launching GUI...")
    root = tk.Tk()
    app = App(root)
    root.mainloop()