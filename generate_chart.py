import matplotlib.pyplot as plt
import numpy as np

# Data from recent C execution
sizes = [100, 300, 500, 1000, 10000]
bubble_sort = [0.000028, 0.000159, 0.000413, 0.001656, 0.243852]
merge_sort = [0.000011, 0.000031, 0.000051, 0.000110, 0.002157]
quick_sort = [0.000005, 0.000019, 0.000034, 0.000078, 0.001150]

plt.figure(figsize=(12, 8))

# Define colors for a premium look
colors = {
    'Bubble Sort': '#FF5733',  # Vibrant Red/Orange
    'Merge Sort': '#33FF57',   # Bright Green
    'Quick Sort': '#3357FF'    # Bright Blue
}

# Plot lines
plt.plot(sizes, bubble_sort, marker='o', linestyle='-', color=colors['Bubble Sort'], label='Bubble Sort', linewidth=2, markersize=8)
plt.plot(sizes, merge_sort, marker='s', linestyle='--', color=colors['Merge Sort'], label='Merge Sort', linewidth=2, markersize=8)
plt.plot(sizes, quick_sort, marker='^', linestyle=':', color=colors['Quick Sort'], label='Quick Sort', linewidth=2, markersize=8)

# Logarithmic scaling for better visualization of different magnitudes
plt.yscale('log')
plt.xscale('log') # Also log for sizes if they span orders of magnitude (100 to 10000)

# Customize title and labels
plt.title('Evolution of Sorting Algorithm Performance', fontsize=18, fontweight='bold', pad=20)
plt.xlabel('Vector Size (N)', fontsize=14, fontweight='bold')
plt.ylabel('Time (seconds) - Log Scale', fontsize=14, fontweight='bold')

# Add values above/near the points
for i, size in enumerate(sizes):
    # Bubble Sort label
    plt.text(size, bubble_sort[i], f'{bubble_sort[i]:.6f}s', fontsize=9, verticalalignment='bottom', horizontalalignment='right', color=colors['Bubble Sort'], fontweight='bold')
    # Merge Sort label
    plt.text(size, merge_sort[i], f'{merge_sort[i]:.6f}s', fontsize=9, verticalalignment='top', horizontalalignment='left', color=colors['Merge Sort'], fontweight='bold')
    # Quick Sort label
    plt.text(size, quick_sort[i], f'{quick_sort[i]:.6f}s', fontsize=9, verticalalignment='bottom', horizontalalignment='left', color=colors['Quick Sort'], fontweight='bold')

# Grid and Legend
plt.grid(True, which="both", ls="-", alpha=0.2)
plt.legend(fontsize=12, loc='upper left', frameon=True, shadow=True)

# Final adjustments
plt.tight_layout()

# Save the chart
plt.savefig('grafico_evolucao_completo.png', dpi=300)
print("Chart generated successfully: grafico_evolucao_completo.png")
