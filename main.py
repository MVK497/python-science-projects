import random
import tkinter as tk
from tkinter import messagebox


class GuessNumberGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("猜数字游戏")
        self.resizable(False, False)
        self.target = random.randint(1, 100)
        self.attempts = 0
        self.create_widgets()

    def create_widgets(self):
        self.label_intro = tk.Label(self, text="我已经想好了一个 1 到 100 之间的数字，你来猜吧。")
        self.label_intro.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5))

        self.label_prompt = tk.Label(self, text="请输入你的猜测：")
        self.label_prompt.grid(row=1, column=0, sticky="e", padx=(10, 5), pady=5)

        self.entry_guess = tk.Entry(self, width=15)
        self.entry_guess.grid(row=1, column=1, sticky="w", padx=(0, 10), pady=5)

        self.button_guess = tk.Button(self, text="提交", command=self.submit_guess)
        self.button_guess.grid(row=2, column=0, columnspan=2, pady=5)

        self.label_result = tk.Label(self, text="", fg="blue")
        self.label_result.grid(row=3, column=0, columnspan=2, padx=10, pady=5)

        self.button_restart = tk.Button(self, text="重新开始", command=self.reset_game)
        self.button_restart.grid(row=4, column=0, columnspan=2, pady=(0, 10))

    def submit_guess(self):
        guess_text = self.entry_guess.get().strip()
        if not guess_text:
            self.update_message("请输入一个数字。")
            return

        try:
            guess = int(guess_text)
        except ValueError:
            self.update_message("请输入一个有效的整数。")
            return

        if guess < 1 or guess > 100:
            self.update_message("数字范围是 1 到 100。")
            return

        self.attempts += 1
        if guess < self.target:
            self.update_message("太小了，请再试一次。")
        elif guess > self.target:
            self.update_message("太大了，请再试一次。")
        else:
            self.update_message(f"恭喜你，猜对了！答案是 {self.target}。你一共猜了 {self.attempts} 次。")
            messagebox.showinfo("猜数字游戏", f"你猜对了！答案是 {self.target}。\n共猜了 {self.attempts} 次。")

    def update_message(self, text):
        self.label_result.config(text=text)

    def reset_game(self):
        self.target = random.randint(1, 100)
        self.attempts = 0
        self.entry_guess.delete(0, tk.END)
        self.update_message("游戏已重置，请继续猜测。")


def run_gui():
    try:
        app = GuessNumberGame()
        app.mainloop()
    except tk.TclError:
        print("无法创建图形界面，请检查是否安装了 Tkinter。")
        print("请在命令行中运行：python main.py")
        guess_number()


def guess_number():
    target = random.randint(1, 100)
    attempts = 0

    print("欢迎来到猜数字游戏！")
    print("我已经想好了一个 1 到 100 之间的数字，你来猜吧。")

    while True:
        attempts += 1
        try:
            guess = int(input("请输入你的猜测："))
        except ValueError:
            print("请输入一个有效的整数。")
            continue

        if guess < 1 or guess > 100:
            print("数字范围是 1 到 100，请重新输入。")
            continue

        if guess < target:
            print("太小了，请再试一次。")
        elif guess > target:
            print("太大了，请再试一次。")
        else:
            print(f"恭喜你，猜对了！答案是 {target}。")
            print(f"你一共猜了 {attempts} 次。")
            break


if __name__ == "__main__":
    run_gui()
