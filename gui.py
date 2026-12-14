import tkinter as tk

root = tk.Tk()



welcome_message = tk.Label(root, text = "Hallo!").grid(row = 0, padx = 5, pady=20)
semester = tk.Label(root, text = "Semester 1").grid(row = 1, column = 0, padx = 5, pady=5)
average_grade_caption = tk.Label(root, text = "Notendurchschnitt").grid(row = 2, column = 1, padx=(150,20), pady=(30, 0))
average_grade = tk.Label(root, text = "2,0").grid(row = 3, column = 1, padx=(150,20))
finished_modules = tk.Label(root, text = "abgeschlossene Module 3/30").grid(row = 1, column = 1, padx=(150,20))
module_1 = tk.Button(root, text = "Kurs 1").grid(row = 2, column = 0)
module_2 = tk.Button(root, text = "Kurs 2").grid(row = 3, column = 0)
book_module = tk.Button(root, text = "weiteren Kurs buchen").grid(row = 4, column = 0, pady = (40, 20), padx = (20, 5))

root.mainloop()