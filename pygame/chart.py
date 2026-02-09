import matplotlib.pyplot as plt

# Given values
metrics = ["Precision", "Recall", "F1-Score"]
values = [0.798362892223738, 0.5806707680095257, 2 * (0.798362892223738 * 0.5806707680095257) / (0.798362892223738 + 0.5806707680095257)]

# Create the bar chart
plt.figure(figsize=(6, 4))
plt.bar(metrics, values, color=["blue", "green", "red"])
plt.ylim(0, 1)

# Add labels and title
plt.xlabel("Metrics")
plt.ylabel("Values")
plt.title("Performance Metrics")

# Annotate values on bars
for i, v in enumerate(values):
    plt.text(i, v + 0.02, f"{v:.2f}", ha='center', fontsize=10)

# Save as JPEG file
plt.savefig("performance_metrics.jpeg", format='jpeg', dpi=300)
plt.show()
