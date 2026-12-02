# Cross-Ensemble Intrinsic Physical Law Discovery via PySR: `LBHB_Fraction`

This report presents the robust analytical constitutive equations discovered across the full 6-system orthogonal state space (48006 production frames) using multi-run Symbolic Regression.

## 1. Experimental Settings
- **Target Property**: `LBHB_Fraction`
- **Total Samples Pooled**: 48006 frames (W=1, S=1 across 6 AIMD systems)
- **Total Independent PySR Runs**: 10
- **Iterations Per Run**: 200
- **Candidate Physical Descriptors**: 25 features (`n_hbonds`, `betti_0`, `betti_1`, `euler_characteristic`, `clustering_coefficient`, `total_persistence_H0`, `total_persistence_H1`, `n_features_H0`, `n_features_H1`, `mean_lifetime_H0`, `mean_lifetime_H1`, `Z_GDS_A`, `N_Interfacial_Water`, `HBonds_per_Interfacial_Water`, `interface_cutoff_A`, `E_Langevin_peak_Vnm`, `E_Poisson_peak_Vnm`, `cos_theta_peak`, `eps_eff_interfacial`, `eps_eff_global`, `potential_drop_V`, `surface_charge_mC_m2`, `tau_HB_fs`, `state_0D3A`, `state_2D2A`)

## 2. Robust Consensus Physical Laws (Voting Analysis)

| Rank | Discovered Analytical Law | Vote Count | Frequency | 
| :---: | :--- | :---: | :---: |
| 1 | `LBHB_Fraction = 0.0468*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)` | 2/10 | 20.0% |
| 2 | `LBHB_Fraction = 0.0468876952199885*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)` | 2/10 | 20.0% |
| 3 | `LBHB_Fraction = 0.00813/(E_Poisson_peak_Vnm + 0.136/(eps_eff_global - mean_lifetime_H0))` | 1/10 | 10.0% |
| 4 | `LBHB_Fraction = 0.00184 - 0.000113/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.842)` | 1/10 | 10.0% |
| 5 | `LBHB_Fraction = 0.00857/(E_Poisson_peak_Vnm + 0.136/(eps_eff_global - mean_lifetime_H0))` | 1/10 | 10.0% |
| 6 | `LBHB_Fraction = 0.00859/(E_Poisson_peak_Vnm - 0.135/(-eps_eff_global + mean_lifetime_H0))` | 1/10 | 10.0% |
| 7 | `LBHB_Fraction = 0.00842/(E_Poisson_peak_Vnm - 0.136/(-eps_eff_global + mean_lifetime_H0))` | 1/10 | 10.0% |
| 8 | `LBHB_Fraction = 0.0085/(E_Poisson_peak_Vnm - 0.136/(-eps_eff_global + mean_lifetime_H0))` | 1/10 | 10.0% |

> [!IMPORTANT]
> **Consensus Physical Law Discovered:**
> $$LBHB\_Fraction = 0.0468*exp(E\_Langevin\_peak\_Vnm - E\_Poisson\_peak\_Vnm)$$
> This mathematical form emerged with 2/10 consensus frequency across independent runs initialized from distinct random seeds.

## 3. Physical Descriptor Recurrence Stability Selection

| Physical Descriptor | Occurrence Count | Stability Score | Priority |
| :--- | :---: | :---: | :---: |
| `E_Poisson_peak_Vnm` | 110/149 | 73.8% | High |
| `eps_eff_global` | 88/149 | 59.1% | High |
| `mean_lifetime_H0` | 87/149 | 58.4% | High |
| `tau_HB_fs` | 52/149 | 34.9% | Medium |
| `total_persistence_H1` | 38/149 | 25.5% | Medium |
| `mean_lifetime_H1` | 27/149 | 18.1% | Low |
| `E_Langevin_peak_Vnm` | 24/149 | 16.1% | Low |
| `interface_cutoff_A` | 16/149 | 10.7% | Low |
| `surface_charge_mC_m2` | 16/149 | 10.7% | Low |
| `total_persistence_H0` | 10/149 | 6.7% | Low |
| `state_0D3A` | 10/149 | 6.7% | Low |
| `betti_1` | 7/149 | 4.7% | Low |
| `Z_GDS_A` | 6/149 | 4.0% | Low |
| `eps_eff_interfacial` | 6/149 | 4.0% | Low |
| `euler_characteristic` | 4/149 | 2.7% | Low |
| `potential_drop_V` | 4/149 | 2.7% | Low |
| `n_hbonds` | 3/149 | 2.0% | Low |
| `clustering_coefficient` | 1/149 | 0.7% | Low |
| `cos_theta_peak` | 1/149 | 0.7% | Low |

## 4. Pareto Front Details from All Independent Runs

<details>
<summary><b>Run 1 (Seed: 42) — Best Equation: `0.00813/(E_Poisson_peak_Vnm + 0.136/(eps_eff_global - mean_lifetime_H0))`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023396066` | `0.00233960660000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46281296 / tau_HB_fs` | `0.46281296/tau_HB_fs` |
| 5 | 1.139304e-06 | 0.1116 | `0.06950561 - (28.508638 / total_persistence_H0)` | `0.06950561 - 28.508638/total_persistence_H0` |
| 6 | 9.390887e-07 | 0.1933 | `0.046799254 / exp(E_Poisson_peak_Vnm - E_Langevin_peak_Vnm)` | `0.046799254/exp(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm)` |
| 7 | 8.855977e-07 | 0.0586 | `(-0.00020081202 / (eps_eff_global - mean_lifetime_H0)) - -0.0021014535` | `-1*(-0.0021014535) - 0.00020081202/(eps_eff_global - mean_lifetime_H0)` |
| 8 | 8.401618e-07 | 0.0527 | `-0.002611948 / ((exp(mean_lifetime_H1) + E_Langevin_peak_Vnm) - E_Poisson_peak_Vnm)` | `-0.002611948/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + exp(mean_lifetime_H1))` |
| 9 | 6.673231e-07 | 0.2303 | `0.008128146 / ((0.13576198 / (eps_eff_global - mean_lifetime_H0)) + E_Poisson_peak_Vnm)` | `0.008128146/(E_Poisson_peak_Vnm + 0.13576198/(eps_eff_global - mean_lifetime_H0))` |
| 11 | 6.103457e-07 | 0.0446 | `(-9.4499905e-5 / (E_Poisson_peak_Vnm + (-0.8407458 - mean_lifetime_H0))) - (-0.0076746643 / E_Poisson_peak_Vnm)` | `-9.4499905e-5/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.8407458) - (-1)*0.0076746643/E_Poisson_peak_Vnm` |
| 12 | 6.057537e-07 | 0.0076 | `(-9.4476774e-5 / log((E_Poisson_peak_Vnm / 0.9591632) - mean_lifetime_H0)) - (-0.007860558 / E_Poisson_peak_Vnm)` | `-9.4476774e-5/log(1.0425754449295*E_Poisson_peak_Vnm - mean_lifetime_H0) + 0.007860558/E_Poisson_peak_Vnm` |
| 13 | 5.851109e-07 | 0.0347 | `mean_lifetime_H1 * ((-0.00019976917 / (eps_eff_global + (0.029769102 - mean_lifetime_H0))) + (0.013822986 / E_Poisson_peak_Vnm))` | `mean_lifetime_H1*(-0.00019976917/(eps_eff_global - mean_lifetime_H0 + 0.029769102) + 0.013822986/E_Poisson_peak_Vnm)` |
| 14 | 5.785241e-07 | 0.0113 | `((E_Langevin_peak_Vnm * -0.00010059704) / (log(E_Poisson_peak_Vnm - mean_lifetime_H0) + 0.17080237)) - (-0.007906807 / E_Poisson_peak_Vnm)` | `-0.00010059704*E_Langevin_peak_Vnm/(log(E_Poisson_peak_Vnm - mean_lifetime_H0) + 0.17080237) + 0.007906807/E_Poisson_peak_Vnm` |
| 15 | 5.225668e-07 | 0.1017 | `total_persistence_H1 * ((-2.9937944e-6 / ((eps_eff_global - mean_lifetime_H0) + 0.029688358)) + ((0.04115709 / tau_HB_fs) / E_Poisson_peak_Vnm))` | `total_persistence_H1*(-2.9937944e-6/(eps_eff_global - mean_lifetime_H0 + 0.029688358) + 0.04115709/(E_Poisson_peak_Vnm*tau_HB_fs))` |
| 17 | 5.090795e-07 | 0.0131 | `((-0.00014685455 / ((2.086416 / betti_1) + (eps_eff_global - mean_lifetime_H0))) + ((2.694209 / tau_HB_fs) / E_Poisson_peak_Vnm)) * mean_lifetime_H1` | `mean_lifetime_H1*(-0.00014685455/(eps_eff_global - mean_lifetime_H0 + 2.086416/betti_1) + 2.694209/(E_Poisson_peak_Vnm*tau_HB_fs))` |
| 19 | 4.983615e-07 | 0.0106 | `((-0.0001432857 / (eps_eff_global + ((2.0895383 / betti_1) - mean_lifetime_H0))) + ((2.0895383 / tau_HB_fs) / (E_Poisson_peak_Vnm - 0.8711101))) * mean_lifetime_H1` | `mean_lifetime_H1*(-0.0001432857/(eps_eff_global - mean_lifetime_H0 + 2.0895383/betti_1) + 2.0895383/(tau_HB_fs*(E_Poisson_peak_Vnm - 1*0.8711101)))` |

</details>

<details>
<summary><b>Run 2 (Seed: 43) — Best Equation: `0.0468*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.002339797` | `0.00233979700000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.4628138 / tau_HB_fs` | `0.4628138/tau_HB_fs` |
| 5 | 1.139084e-06 | 0.1117 | `(-27.556341 / total_persistence_H0) - -0.06725705` | `-1*(-0.06725705) - 27.556341/total_persistence_H0` |
| 6 | 9.390857e-07 | 0.1931 | `0.046824344 / exp(E_Poisson_peak_Vnm - E_Langevin_peak_Vnm)` | `0.046824344/exp(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm)` |
| 7 | 8.847213e-07 | 0.0596 | `0.006926192 / (E_Poisson_peak_Vnm + (surface_charge_mC_m2 / interface_cutoff_A))` | `0.006926192/(E_Poisson_peak_Vnm + surface_charge_mC_m2/interface_cutoff_A)` |
| 8 | 8.401618e-07 | 0.0517 | `-0.002612171 / ((exp(mean_lifetime_H1) + E_Langevin_peak_Vnm) - E_Poisson_peak_Vnm)` | `-0.002612171/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + exp(mean_lifetime_H1))` |
| 9 | 7.718389e-07 | 0.0848 | `0.004200058 / (((total_persistence_H1 * -0.2212542) / eps_eff_global) + E_Poisson_peak_Vnm)` | `0.004200058/(E_Poisson_peak_Vnm + total_persistence_H1*(-0.2212542)/eps_eff_global)` |
| 10 | 7.396733e-07 | 0.0426 | `0.003670483 / (((total_persistence_H1 * -0.08367089) / log(eps_eff_global)) + E_Poisson_peak_Vnm)` | `0.003670483/(E_Poisson_peak_Vnm - 0.08367089*total_persistence_H1/log(eps_eff_global))` |
| 11 | 7.088448e-07 | 0.0426 | `0.016589278 / ((((total_persistence_H1 / eps_eff_global) * -0.21841489) + E_Poisson_peak_Vnm) * E_Poisson_peak_Vnm)` | `0.016589278/((E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm + total_persistence_H1*(-0.21841489)/eps_eff_global)))` |
| 12 | 7.049506e-07 | 0.0055 | `0.007386253 / (E_Poisson_peak_Vnm * log((total_persistence_H1 * (-0.1708402 / eps_eff_global)) + E_Poisson_peak_Vnm))` | `0.007386253/(E_Poisson_peak_Vnm*log(E_Poisson_peak_Vnm - 0.1708402*total_persistence_H1/eps_eff_global))` |
| 13 | 6.298625e-07 | 0.1126 | `0.0034642566 / (E_Poisson_peak_Vnm + (((eps_eff_interfacial + (total_persistence_H1 / eps_eff_global)) - surface_charge_mC_m2) * -0.16211987))` | `0.0034642566/(E_Poisson_peak_Vnm + (eps_eff_interfacial - surface_charge_mC_m2 + total_persistence_H1/eps_eff_global)*(-0.16211987))` |
| 15 | 6.144653e-07 | 0.0124 | `0.0034086658 / (E_Poisson_peak_Vnm + (((eps_eff_interfacial + ((total_persistence_H1 - state_0D3A) / eps_eff_global)) - surface_charge_mC_m2) * -0.16400927))` | `0.0034086658/(E_Poisson_peak_Vnm + (eps_eff_interfacial - surface_charge_mC_m2 + (-state_0D3A + total_persistence_H1)/eps_eff_global)*(-0.16400927))` |
| 17 | 6.028584e-07 | 0.0095 | `0.003018208 / (E_Poisson_peak_Vnm + ((((total_persistence_H1 - ((eps_eff_interfacial * surface_charge_mC_m2) + state_0D3A)) / eps_eff_global) + eps_eff_global) * -0.17001475))` | `0.003018208/(E_Poisson_peak_Vnm + (eps_eff_global + (total_persistence_H1 - (eps_eff_interfacial*surface_charge_mC_m2 + state_0D3A))/eps_eff_global)*(-0.17001475))` |
| 19 | 6.010124e-07 | 0.0015 | `0.003018208 / (E_Poisson_peak_Vnm + (-0.17001475 * (((total_persistence_H1 - ((surface_charge_mC_m2 * eps_eff_interfacial) + (E_Langevin_peak_Vnm * state_0D3A))) / eps_eff_global) + eps_eff_global)))` | `0.003018208/(E_Poisson_peak_Vnm - 0.17001475*(eps_eff_global + (total_persistence_H1 - (E_Langevin_peak_Vnm*state_0D3A + eps_eff_interfacial*surface_charge_mC_m2))/eps_eff_global))` |

</details>

<details>
<summary><b>Run 3 (Seed: 44) — Best Equation: `0.0468*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023396611` | `0.00233966110000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.462789 / tau_HB_fs` | `0.462789/tau_HB_fs` |
| 5 | 1.139425e-06 | 0.1115 | `(total_persistence_H0 * 0.00015442935) + -0.06322396` | `total_persistence_H0*0.00015442935 - 0.06322396` |
| 6 | 9.390855e-07 | 0.1934 | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm) * 0.04683048` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)*0.04683048` |
| 7 | 9.227430e-07 | 0.0176 | `0.0026955116 / (E_Poisson_peak_Vnm + (-1.7907487 - E_Langevin_peak_Vnm))` | `0.0026955116/(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm - 1.7907487)` |
| 8 | 8.401618e-07 | 0.0938 | `-0.002611949 / ((E_Langevin_peak_Vnm + exp(mean_lifetime_H1)) - E_Poisson_peak_Vnm)` | `-0.002611949/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + exp(mean_lifetime_H1))` |
| 9 | 7.151760e-07 | 0.1611 | `0.39987102 / (tau_HB_fs + (5.7803164 / (eps_eff_global - mean_lifetime_H0)))` | `0.39987102/(tau_HB_fs + 5.7803164/(eps_eff_global - mean_lifetime_H0))` |
| 10 | 7.008444e-07 | 0.0202 | `0.42158392 / (tau_HB_fs + (exp(interface_cutoff_A) / (eps_eff_global - mean_lifetime_H0)))` | `0.42158392/(tau_HB_fs + exp(interface_cutoff_A)/(eps_eff_global - mean_lifetime_H0))` |
| 11 | 5.901884e-07 | 0.1718 | `1.6067983 / (((5.5190444 / (eps_eff_global - mean_lifetime_H0)) + tau_HB_fs) * E_Poisson_peak_Vnm)` | `1.6067983/((E_Poisson_peak_Vnm*(tau_HB_fs + 5.5190444/(eps_eff_global - mean_lifetime_H0))))` |
| 13 | 5.339768e-07 | 0.0500 | `mean_lifetime_H1 / (tau_HB_fs * ((0.04591642 / (eps_eff_global - mean_lifetime_H0)) + (E_Poisson_peak_Vnm - 2.3669548)))` | `mean_lifetime_H1/((tau_HB_fs*(E_Poisson_peak_Vnm - 1*2.3669548 + 0.04591642/(eps_eff_global - mean_lifetime_H0))))` |
| 14 | 5.300354e-07 | 0.0074 | `0.83978975 / ((E_Poisson_peak_Vnm - exp(mean_lifetime_H1)) * (tau_HB_fs + (5.4436707 / (eps_eff_global - mean_lifetime_H0))))` | `0.83978975/(((E_Poisson_peak_Vnm - exp(mean_lifetime_H1))*(tau_HB_fs + 5.4436707/(eps_eff_global - mean_lifetime_H0))))` |
| 15 | 4.983406e-07 | 0.0617 | `(total_persistence_H1 / betti_1) / (tau_HB_fs * (E_Poisson_peak_Vnm + ((0.04841584 / (eps_eff_global - mean_lifetime_H0)) - 2.3153894)))` | `total_persistence_H1/(betti_1*((tau_HB_fs*(E_Poisson_peak_Vnm - 1*2.3153894 + 0.04841584/(eps_eff_global - mean_lifetime_H0)))))` |
| 17 | 4.926885e-07 | 0.0057 | `(total_persistence_H1 / (0.3883532 * n_hbonds)) / (tau_HB_fs * (E_Poisson_peak_Vnm + ((0.04837892 / (eps_eff_global - mean_lifetime_H0)) - 2.3145356)))` | `total_persistence_H1/(((0.3883532*n_hbonds))*((tau_HB_fs*(E_Poisson_peak_Vnm - 1*2.3145356 + 0.04837892/(eps_eff_global - mean_lifetime_H0)))))` |
| 18 | 4.902762e-07 | 0.0049 | `(total_persistence_H1 / betti_1) / ((tau_HB_fs * (E_Poisson_peak_Vnm - 2.3268023)) + ((log(Z_GDS_A) * 2.4856396) / (eps_eff_global - mean_lifetime_H0)))` | `total_persistence_H1/(betti_1*(tau_HB_fs*(E_Poisson_peak_Vnm - 2.3268023) + 2.4856396*log(Z_GDS_A)/(eps_eff_global - mean_lifetime_H0)))` |
| 19 | 4.902756e-07 | 0.0000 | `(total_persistence_H1 / betti_1) / (((exp(0.9104377) * log(Z_GDS_A)) / (eps_eff_global - mean_lifetime_H0)) + (tau_HB_fs * (E_Poisson_peak_Vnm - 2.3268023)))` | `total_persistence_H1/(betti_1*(tau_HB_fs*(E_Poisson_peak_Vnm - 2.3268023) + 2.48541015936726*log(Z_GDS_A)/(eps_eff_global - mean_lifetime_H0)))` |
| 20 | 4.864053e-07 | 0.0079 | `(total_persistence_H1 / betti_1) / (((E_Poisson_peak_Vnm - 2.3268023) * tau_HB_fs) + (log(Z_GDS_A) * ((2.4933124 / (eps_eff_global - mean_lifetime_H0)) + state_0D3A)))` | `total_persistence_H1/(betti_1*(tau_HB_fs*(E_Poisson_peak_Vnm - 2.3268023) + (state_0D3A + 2.4933124/(eps_eff_global - mean_lifetime_H0))*log(Z_GDS_A)))` |

</details>

<details>
<summary><b>Run 4 (Seed: 45) — Best Equation: `0.0468876952199885*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.002339558` | `0.00233955800000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46283484 / tau_HB_fs` | `0.46283484/tau_HB_fs` |
| 5 | 1.139025e-06 | 0.1117 | `0.06754959 - (27.679647 / total_persistence_H0)` | `0.06754959 - 27.679647/total_persistence_H0` |
| 6 | 9.390851e-07 | 0.1930 | `exp((E_Langevin_peak_Vnm + -3.0611806) - E_Poisson_peak_Vnm)` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm - 3.0611806)` |
| 7 | 8.847252e-07 | 0.0596 | `0.006933221 / ((surface_charge_mC_m2 / interface_cutoff_A) + E_Poisson_peak_Vnm)` | `0.006933221/(E_Poisson_peak_Vnm + surface_charge_mC_m2/interface_cutoff_A)` |
| 9 | 6.519443e-07 | 0.1527 | `0.008539569 / (E_Poisson_peak_Vnm + (-0.13564639 / (mean_lifetime_H0 - eps_eff_global)))` | `0.008539569/(E_Poisson_peak_Vnm - 0.13564639/(-eps_eff_global + mean_lifetime_H0))` |
| 11 | 6.085854e-07 | 0.0344 | `(0.03305289 / E_Poisson_peak_Vnm) / ((-0.13360195 / (mean_lifetime_H0 - eps_eff_global)) + E_Poisson_peak_Vnm)` | `0.03305289/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm - 0.13360195/(-eps_eff_global + mean_lifetime_H0)))` |
| 12 | 6.033364e-07 | 0.0087 | `0.009378187 / ((exp(surface_charge_mC_m2) + E_Poisson_peak_Vnm) + (-0.13077378 / (mean_lifetime_H0 - eps_eff_global)))` | `0.009378187/(E_Poisson_peak_Vnm + exp(surface_charge_mC_m2) - 0.13077378/(-eps_eff_global + mean_lifetime_H0))` |
| 13 | 5.851145e-07 | 0.0307 | `((0.013825745 / E_Poisson_peak_Vnm) + (0.00020084486 / ((mean_lifetime_H0 + -0.029513156) - eps_eff_global))) * mean_lifetime_H1` | `mean_lifetime_H1*(0.00020084486/(-eps_eff_global + mean_lifetime_H0 - 0.029513156) + 0.013825745/E_Poisson_peak_Vnm)` |
| 14 | 5.562536e-07 | 0.0506 | `(0.036354456 / E_Poisson_peak_Vnm) / (((-0.12802775 / (mean_lifetime_H0 - eps_eff_global)) + exp(surface_charge_mC_m2)) + E_Poisson_peak_Vnm)` | `0.036354456/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm + exp(surface_charge_mC_m2) - 0.12802775/(-eps_eff_global + mean_lifetime_H0)))` |
| 15 | 5.480909e-07 | 0.0148 | `(((0.0016158718 / (mean_lifetime_H0 - eps_eff_global)) - -0.014090902) / E_Poisson_peak_Vnm) + (0.0020776042 / (E_Langevin_peak_Vnm - interface_cutoff_A))` | `0.0020776042/(E_Langevin_peak_Vnm - interface_cutoff_A) + (-1*(-0.014090902) + 0.0016158718/(-eps_eff_global + mean_lifetime_H0))/E_Poisson_peak_Vnm` |
| 16 | 5.145594e-07 | 0.0631 | `(total_persistence_H1 * (0.00093945913 / E_Poisson_peak_Vnm)) / (((-0.13063422 / (mean_lifetime_H0 - eps_eff_global)) + exp(surface_charge_mC_m2)) + E_Poisson_peak_Vnm)` | `total_persistence_H1*0.00093945913/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm + exp(surface_charge_mC_m2) - 0.13063422/(-eps_eff_global + mean_lifetime_H0)))` |
| 17 | 5.119455e-07 | 0.0051 | `(0.0018762886 / (E_Langevin_peak_Vnm - interface_cutoff_A)) + ((((mean_lifetime_H1 / (mean_lifetime_H0 - eps_eff_global)) * 0.0026163575) - -0.013676022) / E_Poisson_peak_Vnm)` | `0.0018762886/(E_Langevin_peak_Vnm - interface_cutoff_A) + (mean_lifetime_H1*0.0026163575/(-eps_eff_global + mean_lifetime_H0) - 1*(-0.013676022))/E_Poisson_peak_Vnm` |
| 18 | 5.020016e-07 | 0.0196 | `((total_persistence_H1 * 0.000915765) / E_Poisson_peak_Vnm) / (exp(surface_charge_mC_m2) + (E_Poisson_peak_Vnm + (-0.17810765 / ((mean_lifetime_H0 + 0.019268554) - eps_eff_global))))` | `total_persistence_H1*0.000915765/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm + exp(surface_charge_mC_m2) - 0.17810765/(-eps_eff_global + mean_lifetime_H0 + 0.019268554)))` |
| 19 | 5.014481e-07 | 0.0011 | `((Z_GDS_A * 1.3045617e-5) / ((mean_lifetime_H0 + -0.01420153) - eps_eff_global)) + ((-0.0014273352 / (interface_cutoff_A - E_Langevin_peak_Vnm)) - (-0.012405322 / E_Poisson_peak_Vnm))` | `Z_GDS_A*1.3045617e-5/(-eps_eff_global + mean_lifetime_H0 - 0.01420153) - 0.0014273352/(-E_Langevin_peak_Vnm + interface_cutoff_A) - (-1)*0.012405322/E_Poisson_peak_Vnm` |
| 20 | 4.975453e-07 | 0.0078 | `total_persistence_H1 * ((0.0009314183 / E_Poisson_peak_Vnm) / (exp(surface_charge_mC_m2 + 0.19486482) + (E_Poisson_peak_Vnm + (-0.17264704 / ((mean_lifetime_H0 + 0.015685784) - eps_eff_global)))))` | `total_persistence_H1*0.0009314183/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm + exp(surface_charge_mC_m2 + 0.19486482) - 0.17264704/(-eps_eff_global + mean_lifetime_H0 + 0.015685784)))` |

</details>

<details>
<summary><b>Run 5 (Seed: 46) — Best Equation: `0.00184 - 0.000113/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.842)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023395582` | `0.00233955820000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46283346 / tau_HB_fs` | `0.46283346/tau_HB_fs` |
| 5 | 1.138989e-06 | 0.1117 | `0.0677594 - (27.769789 / total_persistence_H0)` | `0.0677594 - 27.769789/total_persistence_H0` |
| 6 | 9.390853e-07 | 0.1930 | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm) * 0.046832267` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)*0.046832267` |
| 7 | 8.855976e-07 | 0.0586 | `(-0.00020061273 / (eps_eff_global - mean_lifetime_H0)) - -0.0021018172` | `-1*(-0.0021018172) - 0.00020061273/(eps_eff_global - mean_lifetime_H0)` |
| 8 | 8.401618e-07 | 0.0527 | `-0.0026122073 / ((E_Langevin_peak_Vnm + exp(mean_lifetime_H1)) - E_Poisson_peak_Vnm)` | `-0.0026122073/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + exp(mean_lifetime_H1))` |
| 9 | 6.808040e-07 | 0.2103 | `(-0.000112752554 / ((E_Poisson_peak_Vnm - mean_lifetime_H0) + -0.84240687)) - -0.0018370048` | `-1*(-0.0018370048) - 0.000112752554/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.84240687)` |
| 11 | 6.103268e-07 | 0.0546 | `(9.42546e-5 / ((mean_lifetime_H0 - -0.8406857) - E_Poisson_peak_Vnm)) - (-0.007676872 / E_Poisson_peak_Vnm)` | `9.42546e-5/(-E_Poisson_peak_Vnm + mean_lifetime_H0 - 1*(-0.8406857)) - (-1)*0.007676872/E_Poisson_peak_Vnm` |
| 12 | 6.060172e-07 | 0.0071 | `(-0.00012217727 / ((E_Poisson_peak_Vnm - mean_lifetime_H0) + -0.8430864)) - (-0.0029027567 / exp(cos_theta_peak))` | `-(-1)*0.0029027567/exp(cos_theta_peak) - 0.00012217727/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.8430864)` |
| 13 | 5.724174e-07 | 0.0570 | `((-0.0008289179 / (eps_eff_interfacial * ((-0.84267205 - mean_lifetime_H0) + E_Poisson_peak_Vnm))) - -0.0074336203) / E_Poisson_peak_Vnm` | `(-1*(-0.0074336203) - 0.0008289179*1/(eps_eff_interfacial*(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.84267205)))/E_Poisson_peak_Vnm` |
| 15 | 5.304644e-07 | 0.0381 | `((-0.00013058164 / ((E_Poisson_peak_Vnm - mean_lifetime_H0) + -0.84410447)) + 0.0015607172) + ((potential_drop_V - eps_eff_global) * -0.00027526135)` | `(-eps_eff_global + potential_drop_V)*(-0.00027526135) + 0.0015607172 - 0.00013058164/(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.84410447)` |
| 17 | 5.024671e-07 | 0.0271 | `(((potential_drop_V - eps_eff_global) * -0.0002814251) + 0.0015622177) + ((-0.008011728 / betti_1) / ((E_Poisson_peak_Vnm + -0.8441162) - mean_lifetime_H0))` | `(-eps_eff_global + potential_drop_V)*(-0.0002814251) + 0.0015622177 - 0.008011728/(betti_1*(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.8441162))` |
| 19 | 4.708197e-07 | 0.0325 | `(((potential_drop_V - eps_eff_global) * -0.00026448094) + (-0.008011164 / (eps_eff_interfacial - (((E_Poisson_peak_Vnm - mean_lifetime_H0) + -0.87748873) * euler_characteristic)))) + 0.0015091569` | `(-eps_eff_global + potential_drop_V)*(-0.00026448094) + 0.0015091569 - 0.008011164/(eps_eff_interfacial - euler_characteristic*(E_Poisson_peak_Vnm - mean_lifetime_H0 - 0.87748873))` |

</details>

<details>
<summary><b>Run 6 (Seed: 47) — Best Equation: `0.00857/(E_Poisson_peak_Vnm + 0.136/(eps_eff_global - mean_lifetime_H0))`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023397943` | `0.00233979430000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.4627932 / tau_HB_fs` | `0.4627932/tau_HB_fs` |
| 5 | 1.138976e-06 | 0.1117 | `(-27.845503 / total_persistence_H0) + 0.06793644` | `0.06793644 - 27.845503/total_persistence_H0` |
| 6 | 9.390854e-07 | 0.1930 | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm) * 0.04683246` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)*0.04683246` |
| 7 | 8.847212e-07 | 0.0596 | `0.006928562 / (E_Poisson_peak_Vnm + (surface_charge_mC_m2 / interface_cutoff_A))` | `0.006928562/(E_Poisson_peak_Vnm + surface_charge_mC_m2/interface_cutoff_A)` |
| 8 | 8.183134e-07 | 0.0780 | `0.0020208939 / exp(-0.066449 / (mean_lifetime_H0 - eps_eff_global))` | `0.0020208939/exp(-0.066449/(-eps_eff_global + mean_lifetime_H0))` |
| 9 | 6.519794e-07 | 0.2272 | `0.008570824 / ((0.13550608 / (eps_eff_global - mean_lifetime_H0)) + E_Poisson_peak_Vnm)` | `0.008570824/(E_Poisson_peak_Vnm + 0.13550608/(eps_eff_global - mean_lifetime_H0))` |
| 11 | 5.924417e-07 | 0.0479 | `(1.6085404 / tau_HB_fs) / (E_Poisson_peak_Vnm + (0.12523814 / (eps_eff_global - mean_lifetime_H0)))` | `1.6085404/(tau_HB_fs*(E_Poisson_peak_Vnm + 0.12523814/(eps_eff_global - mean_lifetime_H0)))` |
| 13 | 5.482899e-07 | 0.0387 | `((total_persistence_H1 / tau_HB_fs) * 0.04138176) / (E_Poisson_peak_Vnm + (0.12925339 / (eps_eff_global - mean_lifetime_H0)))` | `total_persistence_H1*0.04138176/(tau_HB_fs*(E_Poisson_peak_Vnm + 0.12925339/(eps_eff_global - mean_lifetime_H0)))` |
| 14 | 5.453907e-07 | 0.0053 | `exp(-0.055641357 / (eps_eff_global - mean_lifetime_H0)) * (total_persistence_H1 * ((0.040222872 / tau_HB_fs) / E_Poisson_peak_Vnm))` | `exp(-0.055641357/(eps_eff_global - mean_lifetime_H0))*total_persistence_H1*0.040222872/(tau_HB_fs*E_Poisson_peak_Vnm)` |
| 15 | 5.056929e-07 | 0.0756 | `(total_persistence_H1 / (E_Poisson_peak_Vnm + (0.1276343 / (eps_eff_global - mean_lifetime_H0)))) * ((0.15945233 / E_Poisson_peak_Vnm) / tau_HB_fs)` | `total_persistence_H1*0.15945233/((E_Poisson_peak_Vnm + 0.1276343/(eps_eff_global - mean_lifetime_H0))*E_Poisson_peak_Vnm*tau_HB_fs)` |
| 17 | 5.041816e-07 | 0.0015 | `(total_persistence_H1 / ((0.1276343 / (eps_eff_global - mean_lifetime_H0)) + (clustering_coefficient + E_Poisson_peak_Vnm))) * ((0.16103597 / E_Poisson_peak_Vnm) / tau_HB_fs)` | `total_persistence_H1*0.16103597/((E_Poisson_peak_Vnm + clustering_coefficient + 0.1276343/(eps_eff_global - mean_lifetime_H0))*E_Poisson_peak_Vnm*tau_HB_fs)` |
| 18 | 5.010111e-07 | 0.0063 | `(exp((mean_lifetime_H1 * -0.08719263) / (eps_eff_global - mean_lifetime_H0)) * (total_persistence_H1 / tau_HB_fs)) * ((0.15753186 / E_Poisson_peak_Vnm) / E_Poisson_peak_Vnm)` | `exp(mean_lifetime_H1*(-0.08719263)/(eps_eff_global - mean_lifetime_H0))*total_persistence_H1*0.15753186/(tau_HB_fs*E_Poisson_peak_Vnm*E_Poisson_peak_Vnm)` |
| 19 | 4.950003e-07 | 0.0121 | `((0.16191395 / E_Poisson_peak_Vnm) / tau_HB_fs) * (total_persistence_H1 / ((state_0D3A * 0.16893181) + ((0.12927607 / (eps_eff_global - mean_lifetime_H0)) + E_Poisson_peak_Vnm)))` | `0.16191395*total_persistence_H1/(E_Poisson_peak_Vnm*tau_HB_fs*(E_Poisson_peak_Vnm + state_0D3A*0.16893181 + 0.12927607/(eps_eff_global - mean_lifetime_H0)))` |
| 20 | 4.837730e-07 | 0.0229 | `(((0.15668997 / E_Poisson_peak_Vnm) * (total_persistence_H1 / tau_HB_fs)) / E_Poisson_peak_Vnm) * exp(((Z_GDS_A * -0.36706015) / n_hbonds) / (eps_eff_global - mean_lifetime_H0))` | `0.15668997*total_persistence_H1*exp(Z_GDS_A*(-0.36706015)/(n_hbonds*(eps_eff_global - mean_lifetime_H0)))/(E_Poisson_peak_Vnm*E_Poisson_peak_Vnm*tau_HB_fs)` |

</details>

<details>
<summary><b>Run 7 (Seed: 48) — Best Equation: `0.00859/(E_Poisson_peak_Vnm - 0.135/(-eps_eff_global + mean_lifetime_H0))`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023397931` | `0.00233979310000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46278086 / tau_HB_fs` | `0.46278086/tau_HB_fs` |
| 5 | 1.139422e-06 | 0.1115 | `(total_persistence_H0 * 0.00015458869) + -0.06329181` | `total_persistence_H0*0.00015458869 - 0.06329181` |
| 6 | 9.390855e-07 | 0.1934 | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm) * 0.04683061` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)*0.04683061` |
| 7 | 8.847213e-07 | 0.0596 | `0.0069266516 / (E_Poisson_peak_Vnm + (surface_charge_mC_m2 / interface_cutoff_A))` | `0.0069266516/(E_Poisson_peak_Vnm + surface_charge_mC_m2/interface_cutoff_A)` |
| 8 | 8.183124e-07 | 0.0780 | `exp(0.06641731 / (mean_lifetime_H0 - eps_eff_global)) * 0.0020215884` | `exp(0.06641731/(-eps_eff_global + mean_lifetime_H0))*0.0020215884` |
| 9 | 6.520707e-07 | 0.2271 | `0.008592137 / ((-0.13533506 / (mean_lifetime_H0 - eps_eff_global)) + E_Poisson_peak_Vnm)` | `0.008592137/(E_Poisson_peak_Vnm - 0.13533506/(-eps_eff_global + mean_lifetime_H0))` |
| 11 | 6.100227e-07 | 0.0333 | `(0.033007182 / E_Poisson_peak_Vnm) / ((-0.13533506 / (mean_lifetime_H0 - eps_eff_global)) + E_Poisson_peak_Vnm)` | `0.033007182/(E_Poisson_peak_Vnm*(E_Poisson_peak_Vnm - 0.13533506/(-eps_eff_global + mean_lifetime_H0)))` |
| 12 | 5.987446e-07 | 0.0187 | `(total_persistence_H1 * 0.00020676143) * (exp(0.067663684 / (mean_lifetime_H0 - eps_eff_global)) / E_Poisson_peak_Vnm)` | `total_persistence_H1*0.00020676143*exp(0.067663684/(-eps_eff_global + mean_lifetime_H0))/E_Poisson_peak_Vnm` |
| 13 | 5.507822e-07 | 0.0835 | `(2.9958143 - eps_eff_global) / (tau_HB_fs * ((mean_lifetime_H0 - eps_eff_global) * (E_Poisson_peak_Vnm + -1.6464096)))` | `(2.9958143 - eps_eff_global)/((tau_HB_fs*(E_Poisson_peak_Vnm - 1.6464096)*(-eps_eff_global + mean_lifetime_H0)))` |
| 14 | 5.306480e-07 | 0.0372 | `(((3.0086298 - eps_eff_global) / ((mean_lifetime_H0 - eps_eff_global) * tau_HB_fs)) / log(E_Poisson_peak_Vnm)) * mean_lifetime_H1` | `mean_lifetime_H1*(3.0086298 - eps_eff_global)/(tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*log(E_Poisson_peak_Vnm))` |
| 15 | 5.167991e-07 | 0.0264 | `((mean_lifetime_H1 * (3.0081441 - eps_eff_global)) * (2.833864 / E_Poisson_peak_Vnm)) / ((mean_lifetime_H0 - eps_eff_global) * tau_HB_fs)` | `mean_lifetime_H1*(3.0081441 - eps_eff_global)*2.833864/(E_Poisson_peak_Vnm*(tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)))` |
| 16 | 5.115289e-07 | 0.0103 | `(3.0058625 - eps_eff_global) / (tau_HB_fs * (((log(E_Poisson_peak_Vnm) - mean_lifetime_H1) * 3.0459197) * (mean_lifetime_H0 - eps_eff_global)))` | `(3.0058625 - eps_eff_global)/(tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*(-3.0459197*mean_lifetime_H1 + 3.0459197*log(E_Poisson_peak_Vnm)))` |
| 17 | 5.057710e-07 | 0.0113 | `(mean_lifetime_H1 * 2.8271773) * (((2.9881775 - eps_eff_global) / (((mean_lifetime_H0 - eps_eff_global) * tau_HB_fs) - interface_cutoff_A)) / E_Poisson_peak_Vnm)` | `mean_lifetime_H1*2.8271773*(2.9881775 - eps_eff_global)/(-interface_cutoff_A + tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*E_Poisson_peak_Vnm)` |
| 18 | 4.967625e-07 | 0.0180 | `(2.9855864 - eps_eff_global) / (((((log(E_Poisson_peak_Vnm) - mean_lifetime_H1) * (mean_lifetime_H0 - eps_eff_global)) * tau_HB_fs) + -1.3741748) * 3.080992)` | `(2.9855864 - eps_eff_global)/(3.080992*tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*(-mean_lifetime_H1 + log(E_Poisson_peak_Vnm)) - 4.2338215654016)` |
| 19 | 4.886632e-07 | 0.0164 | `((2.9836502 - eps_eff_global) * ((mean_lifetime_H1 * 2.802334) / (((tau_HB_fs * (mean_lifetime_H0 - eps_eff_global)) + -2.579363) + state_0D3A))) / E_Poisson_peak_Vnm` | `(2.9836502 - eps_eff_global)*mean_lifetime_H1*2.802334/((state_0D3A + tau_HB_fs*(-eps_eff_global + mean_lifetime_H0) - 2.579363)*E_Poisson_peak_Vnm)` |
| 20 | 4.793109e-07 | 0.0193 | `(2.9850948 - eps_eff_global) / (((((mean_lifetime_H0 - eps_eff_global) * (tau_HB_fs * (log(E_Poisson_peak_Vnm) - mean_lifetime_H1))) + state_0D3A) + -1.7352284) * 3.0810366)` | `(2.9850948 - eps_eff_global)/(3.0810366*state_0D3A + 3.0810366*tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*(-mean_lifetime_H1 + log(E_Poisson_peak_Vnm)) - 5.34630220975944)` |

</details>

<details>
<summary><b>Run 8 (Seed: 49) — Best Equation: `0.00842/(E_Poisson_peak_Vnm - 0.136/(-eps_eff_global + mean_lifetime_H0))`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.002339509` | `0.00233950900000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46278495 / tau_HB_fs` | `0.46278495/tau_HB_fs` |
| 5 | 1.139420e-06 | 0.1115 | `(total_persistence_H0 * 0.00015468453) - 0.06333237` | `total_persistence_H0*0.00015468453 - 1*0.06333237` |
| 6 | 9.390855e-07 | 0.1934 | `0.046829097 / exp(E_Poisson_peak_Vnm - E_Langevin_peak_Vnm)` | `0.046829097/exp(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm)` |
| 7 | 8.856006e-07 | 0.0586 | `(-0.00020031093 / (eps_eff_global - mean_lifetime_H0)) - -0.0021015592` | `-1*(-0.0021015592) - 0.00020031093/(eps_eff_global - mean_lifetime_H0)` |
| 8 | 8.401639e-07 | 0.0527 | `0.0026105933 / ((E_Poisson_peak_Vnm - exp(mean_lifetime_H1)) - E_Langevin_peak_Vnm)` | `0.0026105933/(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm - exp(mean_lifetime_H1))` |
| 9 | 6.530875e-07 | 0.2519 | `0.0084206555 / (E_Poisson_peak_Vnm - (0.13636346 / (mean_lifetime_H0 - eps_eff_global)))` | `0.0084206555/(E_Poisson_peak_Vnm - 0.13636346/(-eps_eff_global + mean_lifetime_H0))` |
| 11 | 6.222703e-07 | 0.0242 | `(((eps_eff_global - 3.0216806) / (eps_eff_global - mean_lifetime_H0)) * 0.00904357) / E_Poisson_peak_Vnm` | `(eps_eff_global - 1*3.0216806)*0.00904357/((eps_eff_global - mean_lifetime_H0)*E_Poisson_peak_Vnm)` |
| 12 | 6.222701e-07 | 0.0000 | `(eps_eff_global - exp(1.1058131)) * ((0.00904357 / E_Poisson_peak_Vnm) / (eps_eff_global - mean_lifetime_H0))` | `(eps_eff_global - exp(1.1058131))*0.00904357/(E_Poisson_peak_Vnm*(eps_eff_global - mean_lifetime_H0))` |
| 13 | 5.654511e-07 | 0.0958 | `(((mean_lifetime_H1 * 0.014741474) / (eps_eff_global - mean_lifetime_H0)) * (eps_eff_global - 3.0311887)) / E_Poisson_peak_Vnm` | `mean_lifetime_H1*0.014741474*(eps_eff_global - 1*3.0311887)/((eps_eff_global - mean_lifetime_H0)*E_Poisson_peak_Vnm)` |
| 14 | 5.589706e-07 | 0.0115 | `total_persistence_H1 * ((-6.401017e-6 / (eps_eff_global - mean_lifetime_H0)) - (-0.00016141233 / (E_Poisson_peak_Vnm - log(interface_cutoff_A))))` | `total_persistence_H1*(-6.401017e-6/(eps_eff_global - mean_lifetime_H0) + 0.00016141233/(E_Poisson_peak_Vnm - log(interface_cutoff_A)))` |
| 15 | 5.217181e-07 | 0.0690 | `(eps_eff_global - 3.0541697) * (((total_persistence_H1 / (eps_eff_global - mean_lifetime_H0)) - surface_charge_mC_m2) * (0.00021303557 / E_Poisson_peak_Vnm))` | `(eps_eff_global - 1*3.0541697)*(-surface_charge_mC_m2 + total_persistence_H1/(eps_eff_global - mean_lifetime_H0))*0.00021303557/E_Poisson_peak_Vnm` |
| 16 | 5.115264e-07 | 0.0197 | `((-4.258974e-6 / (eps_eff_global + (0.025042571 - mean_lifetime_H0))) - (-0.00015656989 / (E_Poisson_peak_Vnm - log(interface_cutoff_A)))) * total_persistence_H1` | `total_persistence_H1*(-4.258974e-6/(eps_eff_global - mean_lifetime_H0 + 0.025042571) + 0.00015656989/(E_Poisson_peak_Vnm - log(interface_cutoff_A)))` |
| 17 | 5.018797e-07 | 0.0190 | `(((eps_eff_global * 0.00023502053) - 0.0007172533) * (((total_persistence_H1 - potential_drop_V) / (eps_eff_global - mean_lifetime_H0)) - surface_charge_mC_m2)) / E_Poisson_peak_Vnm` | `(-surface_charge_mC_m2 + (-potential_drop_V + total_persistence_H1)/(eps_eff_global - mean_lifetime_H0))*(eps_eff_global*0.00023502053 - 1*0.0007172533)/E_Poisson_peak_Vnm` |
| 18 | 4.898118e-07 | 0.0243 | `((-3.8936046e-6 / ((-1.7156646 / euler_characteristic) + (eps_eff_global - mean_lifetime_H0))) - (0.00015592626 / (log(interface_cutoff_A) - E_Poisson_peak_Vnm))) * total_persistence_H1` | `total_persistence_H1*(-3.8936046e-6/(eps_eff_global - mean_lifetime_H0 - 1.7156646/euler_characteristic) - 0.00015592626/(-E_Poisson_peak_Vnm + log(interface_cutoff_A)))` |
| 19 | 4.753346e-07 | 0.0300 | `((mean_lifetime_H1 / ((eps_eff_global + (-1.7302817 / euler_characteristic)) - mean_lifetime_H0)) - ((total_persistence_H1 / E_Poisson_peak_Vnm) + (interface_cutoff_A - E_Poisson_peak_Vnm))) * -0.00023644576` | `(mean_lifetime_H1/(eps_eff_global - mean_lifetime_H0 - 1.7302817/euler_characteristic) - (-E_Poisson_peak_Vnm + interface_cutoff_A + total_persistence_H1/E_Poisson_peak_Vnm))*(-0.00023644576)` |
| 20 | 4.667610e-07 | 0.0182 | `((-3.9925912e-6 / ((-1.0068424 / (euler_characteristic + Z_GDS_A)) + (eps_eff_global - mean_lifetime_H0))) - (0.00015599656 / (log(interface_cutoff_A) - E_Poisson_peak_Vnm))) * total_persistence_H1` | `total_persistence_H1*(-3.9925912e-6/(eps_eff_global - mean_lifetime_H0 - 1.0068424/(Z_GDS_A + euler_characteristic)) - 0.00015599656/(-E_Poisson_peak_Vnm + log(interface_cutoff_A)))` |

</details>

<details>
<summary><b>Run 9 (Seed: 50) — Best Equation: `0.0085/(E_Poisson_peak_Vnm - 0.136/(-eps_eff_global + mean_lifetime_H0))`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023394295` | `0.00233942950000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.4627477 / tau_HB_fs` | `0.4627477/tau_HB_fs` |
| 5 | 1.139430e-06 | 0.1115 | `(total_persistence_H0 * 0.0001542828) + -0.063161284` | `total_persistence_H0*0.0001542828 - 0.063161284` |
| 6 | 9.390851e-07 | 0.1934 | `exp((E_Langevin_peak_Vnm + -3.0611806) - E_Poisson_peak_Vnm)` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm - 3.0611806)` |
| 7 | 8.847212e-07 | 0.0596 | `0.0069289464 / ((surface_charge_mC_m2 / interface_cutoff_A) + E_Poisson_peak_Vnm)` | `0.0069289464/(E_Poisson_peak_Vnm + surface_charge_mC_m2/interface_cutoff_A)` |
| 8 | 8.401620e-07 | 0.0517 | `0.0026120963 / ((E_Poisson_peak_Vnm - exp(mean_lifetime_H1)) - E_Langevin_peak_Vnm)` | `0.0026120963/(-E_Langevin_peak_Vnm + E_Poisson_peak_Vnm - exp(mean_lifetime_H1))` |
| 9 | 6.521090e-07 | 0.2534 | `0.008498986 / (E_Poisson_peak_Vnm + (-0.13574792 / (mean_lifetime_H0 - eps_eff_global)))` | `0.008498986/(E_Poisson_peak_Vnm - 0.13574792/(-eps_eff_global + mean_lifetime_H0))` |
| 11 | 6.110714e-07 | 0.0325 | `(0.012643841 / (E_Poisson_peak_Vnm + (-0.11862789 / (mean_lifetime_H0 - eps_eff_global)))) + -0.0011045707` | `-0.0011045707 + 0.012643841/(E_Poisson_peak_Vnm - 0.11862789/(-eps_eff_global + mean_lifetime_H0))` |
| 13 | 5.657330e-07 | 0.0385 | `1.7486107 / ((((mean_lifetime_H0 - eps_eff_global) * E_Poisson_peak_Vnm) * tau_HB_fs) / (2.9990282 - eps_eff_global))` | `1.7486107/((E_Poisson_peak_Vnm*tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)/(2.9990282 - eps_eff_global)))` |
| 14 | 5.306480e-07 | 0.0640 | `mean_lifetime_H1 / (log(E_Poisson_peak_Vnm) * ((tau_HB_fs * (mean_lifetime_H0 - eps_eff_global)) / (3.008641 - eps_eff_global)))` | `mean_lifetime_H1*(3.008641 - eps_eff_global)/(tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*log(E_Poisson_peak_Vnm))` |
| 15 | 5.110275e-07 | 0.0377 | `total_persistence_H1 / ((tau_HB_fs * (((mean_lifetime_H0 - eps_eff_global) * -23.153454) * E_Poisson_peak_Vnm)) / (eps_eff_global - 3.0183296))` | `total_persistence_H1/((tau_HB_fs*(-eps_eff_global + mean_lifetime_H0)*(-23.153454)*E_Poisson_peak_Vnm/(eps_eff_global - 1*3.0183296)))` |
| 17 | 4.981515e-07 | 0.0128 | `total_persistence_H1 / ((((mean_lifetime_H0 - eps_eff_global) * tau_HB_fs) + state_0D3A) * ((E_Poisson_peak_Vnm * -23.15342) / (eps_eff_global - 3.0228167)))` | `total_persistence_H1/(((state_0D3A + tau_HB_fs*(-eps_eff_global + mean_lifetime_H0))*E_Poisson_peak_Vnm*(-23.15342)/(eps_eff_global - 1*3.0228167)))` |
| 19 | 4.629335e-07 | 0.0367 | `mean_lifetime_H1 / (((((mean_lifetime_H0 - eps_eff_global) * E_Poisson_peak_Vnm) * tau_HB_fs) - (tau_HB_fs - n_hbonds)) * (0.3529345 / (2.9830592 - eps_eff_global)))` | `mean_lifetime_H1/(((E_Poisson_peak_Vnm*tau_HB_fs*(-eps_eff_global + mean_lifetime_H0) - (-n_hbonds + tau_HB_fs))*0.3529345/(2.9830592 - eps_eff_global)))` |

</details>

<details>
<summary><b>Run 10 (Seed: 51) — Best Equation: `0.0468876952199885*exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.818801e-06 | 0.0000 | `0.0023394376` | `0.00233943760000000` |
| 3 | 1.424156e-06 | 0.1223 | `0.46279138 / tau_HB_fs` | `0.46279138/tau_HB_fs` |
| 5 | 1.139420e-06 | 0.1115 | `(total_persistence_H0 * 0.00015487181) + -0.06341077` | `total_persistence_H0*0.00015487181 - 0.06341077` |
| 6 | 9.390852e-07 | 0.1934 | `exp((E_Langevin_peak_Vnm + -3.0610948) - E_Poisson_peak_Vnm)` | `exp(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm - 3.0610948)` |
| 7 | 9.227427e-07 | 0.0176 | `-0.0026924224 / (E_Langevin_peak_Vnm + (1.7917688 - E_Poisson_peak_Vnm))` | `-0.0026924224/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + 1.7917688)` |
| 8 | 8.401618e-07 | 0.0938 | `-0.0026118706 / ((E_Langevin_peak_Vnm + exp(mean_lifetime_H1)) - E_Poisson_peak_Vnm)` | `-0.0026118706/(E_Langevin_peak_Vnm - E_Poisson_peak_Vnm + exp(mean_lifetime_H1))` |
| 9 | 7.149911e-07 | 0.1613 | `-0.40244594 / ((5.7762485 / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `-0.40244594/(-tau_HB_fs + 5.7762485/(-eps_eff_global + mean_lifetime_H0))` |
| 10 | 7.008686e-07 | 0.0199 | `-0.42232114 / ((exp(interface_cutoff_A) / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `-0.42232114/(-tau_HB_fs + exp(interface_cutoff_A)/(-eps_eff_global + mean_lifetime_H0))` |
| 11 | 5.902003e-07 | 0.1719 | `(-1.6080705 / E_Poisson_peak_Vnm) / ((5.518627 / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `-1.6080705/(E_Poisson_peak_Vnm*(-tau_HB_fs + 5.518627/(-eps_eff_global + mean_lifetime_H0)))` |
| 13 | 5.377493e-07 | 0.0465 | `(mean_lifetime_H1 / (E_Poisson_peak_Vnm + -2.33893)) / (tau_HB_fs - (5.518627 / (mean_lifetime_H0 - eps_eff_global)))` | `mean_lifetime_H1/((E_Poisson_peak_Vnm - 2.33893)*(tau_HB_fs - 5.518627/(-eps_eff_global + mean_lifetime_H0)))` |
| 15 | 5.077248e-07 | 0.0287 | `(total_persistence_H1 * ((-0.07244873 / E_Poisson_peak_Vnm) + 0.007934361)) / ((5.565742 / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `total_persistence_H1*(0.007934361 - 0.07244873/E_Poisson_peak_Vnm)/(-tau_HB_fs + 5.565742/(-eps_eff_global + mean_lifetime_H0))` |
| 16 | 5.077242e-07 | 0.0000 | `((-0.07244873 / E_Poisson_peak_Vnm) + 0.007934361) * (total_persistence_H1 / ((exp(1.7167741) / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs))` | `total_persistence_H1*(0.007934361 - 0.07244873/E_Poisson_peak_Vnm)/(-tau_HB_fs + exp(1.7167741)/(-eps_eff_global + mean_lifetime_H0))` |
| 17 | 4.992494e-07 | 0.0168 | `(total_persistence_H1 * ((-0.07244873 / E_Poisson_peak_Vnm) + 0.007934361)) / (((5.9174013 - state_0D3A) / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `total_persistence_H1*(0.007934361 - 0.07244873/E_Poisson_peak_Vnm)/(-tau_HB_fs + (5.9174013 - state_0D3A)/(-eps_eff_global + mean_lifetime_H0))` |
| 19 | 4.950240e-07 | 0.0042 | `(total_persistence_H1 * ((-0.073019326 / E_Poisson_peak_Vnm) + 0.008004712)) / ((((mean_lifetime_H0 + eps_eff_global) - state_0D3A) / (mean_lifetime_H0 - eps_eff_global)) - tau_HB_fs)` | `total_persistence_H1*(0.008004712 - 0.073019326/E_Poisson_peak_Vnm)/(-tau_HB_fs + (eps_eff_global + mean_lifetime_H0 - state_0D3A)/(-eps_eff_global + mean_lifetime_H0))` |

</details>

