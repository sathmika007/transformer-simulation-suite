import matplotlib.pyplot as plt
import numpy as np

def plot_advanced_dashboard(load, eff, volt, reg, cu_loss, core_loss):
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    
    # 1. Efficiency Curve
    axs[0, 0].plot(load, eff, 'b-', linewidth=2.5, label='Efficiency')
    max_idx = np.argmax(eff)
    axs[0, 0].scatter(load[max_idx], eff[max_idx], color='red', s=50, zorder=5)
    axs[0, 0].set_title(f"Efficiency Curve (Max: {eff[max_idx]:.2f}% @ {load[max_idx]:.1f}% Load)", fontsize=11, fontweight='bold')
    axs[0, 0].set_xlabel("Load Factor (%)")
    axs[0, 0].set_ylabel("Efficiency (%)")
    axs[0, 0].grid(True, linestyle=':')
    
    # 2. Voltage Regulation Profile
    axs[0, 1].plot(load, reg, 'r-', linewidth=2.5)
    axs[0, 1].axhline(0, color='black', linestyle='--', alpha=0.5)
    axs[0, 1].set_title("Voltage Regulation Profile", fontsize=11, fontweight='bold')
    axs[0, 1].set_xlabel("Load Factor (%)")
    axs[0, 1].set_ylabel("Regulation (%)")
    axs[0, 1].grid(True, linestyle=':')

    # 3. Terminal Voltage Drop
    axs[1, 0].plot(load, volt, 'g-', linewidth=2.5)
    axs[1, 0].set_title("Secondary Terminal Voltage vs Load", fontsize=11, fontweight='bold')
    axs[1, 0].set_xlabel("Load Factor (%)")
    axs[1, 0].set_ylabel("Voltage (V)")
    axs[1, 0].grid(True, linestyle=':')

    # 4. Loss Breakdown
    axs[1, 1].plot(load, cu_loss, 'brown', linestyle='-', label='Copper Loss ($I^2R$)')
    axs[1, 1].plot(load, core_loss, 'orange', linestyle='--', label='Core Loss ($V^2/R_c$)')
    axs[1, 1].set_title("Loss Component Breakdown", fontsize=11, fontweight='bold')
    axs[1, 1].set_xlabel("Load Factor (%)")
    axs[1, 1].set_ylabel("Power Loss (W)")
    axs[1, 1].legend()
    axs[1, 1].grid(True, linestyle=':')

    plt.tight_layout()
    plt.savefig('Figure_1.png', dpi=300)  # Overwrites your saved image smoothly
    plt.show()