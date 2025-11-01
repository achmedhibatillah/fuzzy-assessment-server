import numpy as np
import matplotlib.pyplot as plt

# --- Parameter Gaussian ---
c = 0       # mean
a = 2       # lebar kasar
b = 2.0     # jarak visual mirip standar deviasi
x = np.linspace(c - 3*a, c + 3*a, 500)

# Gaussian function
y = np.exp(-0.5 * ((x - c)/a)**2)

# --- Plot ---
fig, ax = plt.subplots(figsize=(6,4))
ax.plot(x, y, color='black', linewidth=2)

ax.set_ylim(0, 1.1)
ax.set_xlim(c-3*a, c+3*a)

# Grid tipis
ax.grid(True, linestyle='--', alpha=0.3)

# Sumbu y: 0 dan 1
ax.set_yticks([0, 1])
ax.set_yticklabels([0, 1])

# Sumbu x: c-a, c, c+a sebagai label/legend
ax.set_xticks([c-a, c, c+a])
ax.set_xticklabels([r'$c-a$', r'$c$', r'$c+a$'])

# Tambahkan "μ(x)" di atas plot
ax.text(0, 1.05, r'$\mu(x)$', fontsize=12,
        verticalalignment='bottom',
        horizontalalignment='left',
        transform=ax.transAxes)

# --- Garis horizontal di tengah kurva untuk b ---
y_b = np.exp(-0.5*((b)/a)**2) - 0.1  # geser sedikit ke bawah
ax.hlines(y_b, c-b, c+b, color='black', linewidth=1)

# Label b di bawah garis
ax.text(c-b, y_b-0.02, 'b', fontsize=12, ha='center', va='top')
ax.text(c+b, y_b-0.02, 'b', fontsize=12, ha='center', va='top')

# Panah di ujung garis b
arrow_size = 0.02
ax.annotate('', xy=(c-b, y_b), xytext=(c-b-arrow_size, y_b),
            arrowprops=dict(arrowstyle='->', color='black'))
ax.annotate('', xy=(c+b, y_b), xytext=(c+b+arrow_size, y_b),
            arrowprops=dict(arrowstyle='->', color='black'))

plt.tight_layout()
plt.savefig('kurva_lonceng_b.png', dpi=300)
plt.close()
