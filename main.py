import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------------
# 1. Load the dataset
# -------------------------------
data = pd.read_csv("data/StudentsPerformance.csv")
print("✅ Data Loaded Successfully!")
print(data.head())

# -------------------------------
# 2. Violin Plot - Score Distribution by Gender
# -------------------------------
plt.figure(figsize=(8, 5))
sns.violinplot(x="gender", y="math score", data=data, palette="coolwarm")
plt.title("Distribution of Math Scores by Gender")
plt.show()

# -------------------------------
# 3. Bar Plot - Average Scores by Subject
# -------------------------------
avg_scores = data[["math score", "reading score", "writing score"]].mean()
avg_scores.plot(kind="bar", color=["skyblue", "lightgreen", "salmon"])
plt.title("Average Scores by Subject")
plt.ylabel("Average Score")
plt.show()

# -------------------------------
# 4. Regression Plot - Study Hours vs Math Score
# -------------------------------
# (If dataset has 'study hours' column; if not, add manually)
if "study_hours" in data.columns:
    sns.regplot(x="study_hours", y="math score", data=data)
    plt.title("Study Hours vs Math Score")
    plt.show()
else:
    print("⚠️ No 'study_hours' column found — skipping regression plot.")