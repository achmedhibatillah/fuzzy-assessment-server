import numpy as np
import matplotlib.pyplot as plt

# --- Parameter Gaussian ---
c = 0       # mean
a = 2       # standar deviasi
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

# Hapus angka di sumbu x
ax.set_xticks([])

# Tambahkan "μ(x)" di atas plot
ax.text(0, 1.05, r'$\mu(x)$', fontsize=12,
        verticalalignment='bottom',
        horizontalalignment='left',
        transform=ax.transAxes)

# --- Garis bantu ---
# Garis vertikal di mean
ax.axvline(c, color='black', linestyle='--', linewidth=1)
ax.text(c, -0.05, 'm', color='black', fontsize=12, ha='center', va='top')

# Garis horizontal ±σ, lebih ke bawah dari kurva
y_sigma = np.exp(-0.5) - 0.1  # geser lebih bawah
ax.hlines(y_sigma, c-a, c+a, color='black', linewidth=1)

# Label σ di ujung kiri dan kanan
ax.text(c-a, y_sigma-0.02, r'$\sigma$', fontsize=12, ha='center', va='top')
ax.text(c+a, y_sigma-0.02, r'$\sigma$', fontsize=12, ha='center', va='top')

# Panah di ujung garis ±σ
arrow_size = 0.02
ax.annotate('', xy=(c-a, y_sigma), xytext=(c-a-arrow_size, y_sigma),
            arrowprops=dict(arrowstyle='->', color='black'))
ax.annotate('', xy=(c+a, y_sigma), xytext=(c+a+arrow_size, y_sigma),
            arrowprops=dict(arrowstyle='->', color='black'))

plt.tight_layout()
plt.savefig('kurva_gaussian.png', dpi=300)
plt.close()
