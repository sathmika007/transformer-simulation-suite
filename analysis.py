import numpy as np

def exact_transformer_analysis(
    vp,          # Primary rated voltage (V)
    turns_ratio, # Ns / Np
    full_load_s, # Full load VA 
    pf,          # Power factor float (0 to 1)
    r1, x1,      # Primary resistance and leakage reactance (Ohms)
    r2, x2,      # Secondary resistance and leakage reactance (Ohms)
    rc, xm,      # Core loss resistance & magnetizing reactance (Ohms)
    is_leading=False
):
    # 100 points of load resolution from 0.1% up to 120% overload
    load_factors = np.linspace(0.001, 1.2, 100) 
    vs_no_load = vp * turns_ratio
    
    # Calculate total equivalent impedance referred directly to the secondary
    r_eq_s = r2 + r1 * (turns_ratio ** 2)
    x_eq_s = x2 + x1 * (turns_ratio ** 2)
    
    # Phase angle (positive for lagging, negative for leading)
    theta = np.arccos(pf)
    if is_leading:
        theta = -theta
        
    efficiency = []
    v_secondary = []
    regulation = []
    core_losses = []
    copper_losses = []

    for x in load_factors:
        s_out = full_load_s * x
        p_out = s_out * pf
        
        # Nominal current magnitude based on rated secondary voltage
        i_s_mag = s_out / vs_no_load if vs_no_load > 0 else 0
        
        # Standard Engineering Phasor drop formula: 
        # V_s = sqrt( V_no_load^2 - (I_s*X_eq*cos(theta) - I_s*R_eq*sin(theta))^2 ) - (I_s*R_eq*cos(theta) + I_s*X_eq*sin(theta))
        drop_real = i_s_mag * r_eq_s * np.cos(theta) + i_s_mag * x_eq_s * np.sin(theta)
        drop_quad = i_s_mag * x_eq_s * np.cos(theta) - i_s_mag * r_eq_s * np.sin(theta)
        
        # Exact magnitude calculation to avoid runaway vector accumulation loops
        v_s_mag = np.sqrt((vs_no_load - drop_real)**2 + drop_quad**2)
        
        # Recalculate exact current based on actual terminal voltage drop
        if v_s_mag > 0:
            i_s_mag = s_out / v_s_mag
            drop_real = i_s_mag * r_eq_s * np.cos(theta) + i_s_mag * x_eq_s * np.sin(theta)
            drop_quad = i_s_mag * x_eq_s * np.cos(theta) - i_s_mag * r_eq_s * np.sin(theta)
            v_s_mag = vs_no_load - drop_real # Clean primary transmission line drop approximation
            
        # Physical losses
        p_cu = (i_s_mag ** 2) * r_eq_s
        p_core = (vp ** 2) / rc if rc > 0 else 0
        
        p_in = p_out + p_cu + p_core
        eff = (p_out / p_in) * 100 if p_in > 0 else 0
        
        # Voltage regulation rate
        reg = ((vs_no_load - v_s_mag) / vs_no_load) * 100

        efficiency.append(eff)
        v_secondary.append(v_s_mag)
        regulation.append(reg)
        copper_losses.append(p_cu)
        core_losses.append(p_core)

    return load_factors * 100, np.array(efficiency), np.array(v_secondary), np.array(regulation), np.array(copper_losses), np.array(core_losses)