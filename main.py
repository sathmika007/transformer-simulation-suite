from analysis import exact_transformer_analysis
from plots import plot_advanced_dashboard

def run_streamlined_pipeline():
    print("=============================================")
    print("   SIMPLIFIED TRANSFORMER SIMULATION SUITE   ")
    print("=============================================\n")

    # Clean realistic inputs to try out: Vp=2400, Ratio=0.1, kVA=50, Z_pu=0.05, PF=0.85
    vp = float(input("1. Primary Rated Voltage (Vp) [V]: "))
    turns_ratio = float(input("2. Turns Ratio (Ns / Np): "))
    kva = float(input("3. Transformer Rating [kVA]: "))
    
    print("\n--- Standardized Estimation Parameters ---")
    z_pu = float(input("4. Percent Impedance Z_pu (e.g., 0.05 for 5%): "))
    pf = float(input("5. Operational Power Factor (0.0 - 1.0): "))

    va_base = kva * 1000.0
    vs_no_load = vp * turns_ratio
    
    z_base = (vs_no_load ** 2) / va_base
    z_actual = z_pu * z_base
    
    r_eq2 = z_actual / 2.7
    x_eq2 = r_eq2 * 2.5
    
    r2 = r_eq2 / 2.0
    x2 = x_eq2 / 2.0
    r1 = r2 / (turns_ratio ** 2)
    x1 = x2 / (turns_ratio ** 2)
    
    rc = (vp ** 2) / (va_base * 0.01)       
    xm = rc / 10.0                            

    print("\n[*] Internal parameters successfully synthesized:")
    print(f"    -> Calculated R1: {r1:.2f} Ω | X1: {x1:.2f} Ω")
    print(f"    -> Calculated R2: {r2:.4f} Ω | X2: {x2:.4f} Ω")
    print(f"    -> Estimated Core Rc: {rc:.1f} Ω")

    print("\n[*] Executing backend analysis pipeline...")
    load, eff, volt, reg, cu_loss, core_loss = exact_transformer_analysis(
        vp, turns_ratio, va_base, pf, r1, x1, r2, x2, rc, xm, is_leading=False
    )

    max_idx = eff.argmax()
    # Pulling indices matching full-load benchmark criteria (~100% load marks index 83)
    fl_idx = int(len(load) * (1.0 / 1.2)) - 1 

    print("\n=============================================")
    print("             SIMULATION RESULTS              ")
    print("=============================================")
    print(f"• No-Load Secondary Voltage : {vs_no_load:.1f} V")
    print(f"• Full-Load Secondary Volt  : {volt[fl_idx]:.2f} V")
    print(f"• Peak Operating Efficiency : {eff[max_idx]:.2f}% @ {load[max_idx]:.1f}% load")
    print(f"• Full-Load Regulation Rate : {reg[fl_idx]:.2f}%")
    print("=============================================\n")
    
    print("[*] Launching system visualization panels...")
    plot_advanced_dashboard(load, eff, volt, reg, cu_loss, core_loss)

if __name__ == "__main__":
    run_streamlined_pipeline()