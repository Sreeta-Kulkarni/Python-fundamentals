import matplotlib.pyplot as plt

# --- Line chart ---
days = [1, 2, 3, 4, 5]
temperature = [30, 32, 31, 29, 33]

plt.plot(days, temperature, marker="o", color="blue")
plt.title("Temperature over 5 Days")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.savefig("line_chart.png")
plt.show()
plt.close()

# --- Bar chart ---
subjects = ["Physics", "Chemistry", "Maths", "Python", "English"]
marks = [85, 78, 92, 95, 80]

plt.bar(subjects, marks, color="green")
plt.title("Marks in Each Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.savefig("bar_chart.png")
plt.show()
plt.close()

# --- Pie chart ---
labels = ["Sleep", "Study", "Leisure", "Exercise", "Other"]
hours = [8, 6, 4, 2, 4]

plt.pie(hours, labels=labels, autopct="%1.1f%%")
plt.title("Daily Time Distribution")
plt.savefig("pie_chart.png")
plt.show()
plt.close()
