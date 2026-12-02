# Cross-Ensemble Intrinsic Physical Law Discovery via PySR: `star_OH`

This report presents the robust analytical constitutive equations discovered across the full 6-system orthogonal state space (48006 production frames) using multi-run Symbolic Regression.

## 1. Experimental Settings
- **Target Property**: `star_OH`
- **Total Samples Pooled**: 48006 frames (W=1, S=1 across 6 AIMD systems)
- **Total Independent PySR Runs**: 10
- **Iterations Per Run**: 200
- **Candidate Physical Descriptors**: 25 features (`n_hbonds`, `betti_0`, `betti_1`, `euler_characteristic`, `clustering_coefficient`, `total_persistence_H0`, `total_persistence_H1`, `n_features_H0`, `n_features_H1`, `mean_lifetime_H0`, `mean_lifetime_H1`, `Z_GDS_A`, `N_Interfacial_Water`, `HBonds_per_Interfacial_Water`, `interface_cutoff_A`, `E_Langevin_peak_Vnm`, `E_Poisson_peak_Vnm`, `cos_theta_peak`, `eps_eff_interfacial`, `eps_eff_global`, `potential_drop_V`, `surface_charge_mC_m2`, `tau_HB_fs`, `LBHB_Fraction`, `state_2D2A`)

## 2. Robust Consensus Physical Laws (Voting Analysis)

| Rank | Discovered Analytical Law | Vote Count | Frequency | 
| :---: | :--- | :---: | :---: |
| 1 | `star_OH = exp(surface_charge_mC_m2)` | 10/10 | 100.0% |

> [!IMPORTANT]
> **Consensus Physical Law Discovered:**
> $$star\_OH = exp(surface\_charge\_mC\_m2)$$
> This mathematical form emerged with 10/10 consensus frequency across independent runs initialized from distinct random seeds.

## 3. Physical Descriptor Recurrence Stability Selection

| Physical Descriptor | Occurrence Count | Stability Score | Priority |
| :--- | :---: | :---: | :---: |
| `surface_charge_mC_m2` | 142/156 | 91.0% | High |
| `total_persistence_H1` | 93/156 | 59.6% | High |
| `interface_cutoff_A` | 66/156 | 42.3% | Medium |
| `Z_GDS_A` | 56/156 | 35.9% | Medium |
| `potential_drop_V` | 29/156 | 18.6% | Low |
| `mean_lifetime_H1` | 28/156 | 17.9% | Low |
| `eps_eff_global` | 26/156 | 16.7% | Low |
| `eps_eff_interfacial` | 16/156 | 10.3% | Low |
| `E_Langevin_peak_Vnm` | 7/156 | 4.5% | Low |
| `E_Poisson_peak_Vnm` | 6/156 | 3.8% | Low |
| `mean_lifetime_H0` | 5/156 | 3.2% | Low |
| `clustering_coefficient` | 4/156 | 2.6% | Low |
| `tau_HB_fs` | 4/156 | 2.6% | Low |
| `n_hbonds` | 1/156 | 0.6% | Low |
| `n_features_H1` | 1/156 | 0.6% | Low |
| `HBonds_per_Interfacial_Water` | 1/156 | 0.6% | Low |
| `cos_theta_peak` | 1/156 | 0.6% | Low |

## 4. Pareto Front Details from All Independent Runs

<details>
<summary><b>Run 1 (Seed: 42) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32575592` | `exp(surface_charge_mC_m2) + 0.32575592` |
| 5 | 3.820071e-01 | 0.0636 | `mean_lifetime_H1 / (0.424209 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.424209 - surface_charge_mC_m2)` |
| 6 | 3.636953e-01 | 0.0491 | `-0.70832187 / (log(mean_lifetime_H1) + surface_charge_mC_m2)` | `-0.70832187/(surface_charge_mC_m2 + log(mean_lifetime_H1))` |
| 7 | 3.501290e-01 | 0.0380 | `Z_GDS_A * ((surface_charge_mC_m2 * 0.014414198) + 0.06591217)` | `Z_GDS_A*(surface_charge_mC_m2*0.014414198 + 0.06591217)` |
| 8 | 3.087462e-01 | 0.1258 | `(total_persistence_H1 + -34.10603) * (exp(surface_charge_mC_m2) / potential_drop_V)` | `(total_persistence_H1 - 34.10603)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 10 | 2.779379e-01 | 0.0526 | `(E_Langevin_peak_Vnm + (exp(surface_charge_mC_m2) * (total_persistence_H1 + -36.294357))) / E_Poisson_peak_Vnm` | `(E_Langevin_peak_Vnm + (total_persistence_H1 - 36.294357)*exp(surface_charge_mC_m2))/E_Poisson_peak_Vnm` |
| 12 | 2.648537e-01 | 0.0241 | `(((-35.700043 + total_persistence_H1) * (-0.11061264 + exp(surface_charge_mC_m2))) + E_Langevin_peak_Vnm) / E_Poisson_peak_Vnm` | `(E_Langevin_peak_Vnm + (total_persistence_H1 - 35.700043)*(exp(surface_charge_mC_m2) - 0.11061264))/E_Poisson_peak_Vnm` |
| 13 | 2.334213e-01 | 0.1263 | `(surface_charge_mC_m2 + (15.616056 / interface_cutoff_A)) * (((total_persistence_H1 - eps_eff_interfacial) * 0.025851637) + -0.73973656)` | `(surface_charge_mC_m2 + 15.616056/interface_cutoff_A)*((-eps_eff_interfacial + total_persistence_H1)*0.025851637 - 0.73973656)` |
| 15 | 2.256170e-01 | 0.0170 | `(Z_GDS_A * (surface_charge_mC_m2 + (15.538871 / interface_cutoff_A))) * ((-1.3382868 / (total_persistence_H1 - eps_eff_interfacial)) + 0.046190426)` | `Z_GDS_A*(0.046190426 - 1.3382868/(-eps_eff_interfacial + total_persistence_H1))*(surface_charge_mC_m2 + 15.538871/interface_cutoff_A)` |
| 16 | 2.186776e-01 | 0.0312 | `(((total_persistence_H1 - eps_eff_global) * -0.06677629) + 1.9270473) * ((surface_charge_mC_m2 + (15.610447 / interface_cutoff_A)) * log(mean_lifetime_H1))` | `(surface_charge_mC_m2 + 15.610447/interface_cutoff_A)*(0.06677629*eps_eff_global - 0.06677629*total_persistence_H1 + 1.9270473)*log(mean_lifetime_H1)` |
| 17 | 2.003154e-01 | 0.0877 | `((((total_persistence_H1 - eps_eff_interfacial) * 0.02323725) - (Z_GDS_A * -0.009523096)) + -0.8532686) * (surface_charge_mC_m2 + (15.70493 / interface_cutoff_A))` | `(surface_charge_mC_m2 + 15.70493/interface_cutoff_A)*(-(-0.009523096)*Z_GDS_A + (-eps_eff_interfacial + total_persistence_H1)*0.02323725 - 0.8532686)` |
| 19 | 1.943306e-01 | 0.0152 | `((15.714454 / interface_cutoff_A) + surface_charge_mC_m2) * ((((total_persistence_H1 - eps_eff_interfacial) * 0.022305898) + -0.7382197) - (Z_GDS_A * (Z_GDS_A * -0.00025870017)))` | `(surface_charge_mC_m2 + 15.714454/interface_cutoff_A)*(-(-0.00025870017)*Z_GDS_A*Z_GDS_A + (-eps_eff_interfacial + total_persistence_H1)*0.022305898 - 0.7382197)` |
| 20 | 1.896095e-01 | 0.0246 | `(((((Z_GDS_A * 0.31570905) + (total_persistence_H1 - eps_eff_global)) * -0.060330093) + 2.11693) * log(mean_lifetime_H1)) * ((15.646031 / interface_cutoff_A) + surface_charge_mC_m2)` | `(surface_charge_mC_m2 + 15.646031/interface_cutoff_A)*(-0.0190467563474416*Z_GDS_A + 0.060330093*eps_eff_global - 0.060330093*total_persistence_H1 + 2.11693)*log(mean_lifetime_H1)` |

</details>

<details>
<summary><b>Run 2 (Seed: 43) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584766` | `exp(surface_charge_mC_m2) + 0.32584766` |
| 5 | 3.820069e-01 | 0.0636 | `mean_lifetime_H1 / (0.42446387 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42446387 - surface_charge_mC_m2)` |
| 6 | 3.636957e-01 | 0.0491 | `-0.70846575 / (log(mean_lifetime_H1) + surface_charge_mC_m2)` | `-0.70846575/(surface_charge_mC_m2 + log(mean_lifetime_H1))` |
| 7 | 3.501289e-01 | 0.0380 | `(surface_charge_mC_m2 + 4.573159) * (Z_GDS_A * 0.014410786)` | `(surface_charge_mC_m2 + 4.573159)*Z_GDS_A*0.014410786` |
| 8 | 3.087582e-01 | 0.1257 | `(total_persistence_H1 + -34.12938) * (exp(surface_charge_mC_m2) / potential_drop_V)` | `(total_persistence_H1 - 34.12938)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 10 | 2.779392e-01 | 0.0526 | `(E_Langevin_peak_Vnm + ((total_persistence_H1 - 36.28692) * exp(surface_charge_mC_m2))) / E_Poisson_peak_Vnm` | `(E_Langevin_peak_Vnm + (total_persistence_H1 - 1*36.28692)*exp(surface_charge_mC_m2))/E_Poisson_peak_Vnm` |
| 12 | 2.666314e-01 | 0.0208 | `(E_Langevin_peak_Vnm + (exp(surface_charge_mC_m2) * (-27.040354 - (total_persistence_H1 * -0.7754437)))) / E_Poisson_peak_Vnm` | `(E_Langevin_peak_Vnm + (-(-0.7754437)*total_persistence_H1 - 27.040354)*exp(surface_charge_mC_m2))/E_Poisson_peak_Vnm` |
| 13 | 2.395769e-01 | 0.1070 | `exp(surface_charge_mC_m2) + ((total_persistence_H1 + ((Z_GDS_A / eps_eff_interfacial) - 42.529037)) / exp(interface_cutoff_A))` | `(Z_GDS_A/eps_eff_interfacial + total_persistence_H1 - 1*42.529037)/exp(interface_cutoff_A) + exp(surface_charge_mC_m2)` |
| 15 | 2.309092e-01 | 0.0184 | `exp(surface_charge_mC_m2) + (((((Z_GDS_A * 0.46869105) * E_Langevin_peak_Vnm) + total_persistence_H1) - 44.552185) / exp(interface_cutoff_A))` | `(Z_GDS_A*0.46869105*E_Langevin_peak_Vnm + total_persistence_H1 - 1*44.552185)/exp(interface_cutoff_A) + exp(surface_charge_mC_m2)` |
| 17 | 2.096574e-01 | 0.0483 | `exp(surface_charge_mC_m2) + (((total_persistence_H1 - 46.001534) + (E_Langevin_peak_Vnm * (Z_GDS_A * 0.59099156))) / (exp(interface_cutoff_A) - surface_charge_mC_m2))` | `exp(surface_charge_mC_m2) + (E_Langevin_peak_Vnm*Z_GDS_A*0.59099156 + total_persistence_H1 - 1*46.001534)/(-surface_charge_mC_m2 + exp(interface_cutoff_A))` |
| 19 | 2.061033e-01 | 0.0085 | `((((Z_GDS_A * Z_GDS_A) * 0.013083835) - potential_drop_V) / exp(interface_cutoff_A)) + (exp(surface_charge_mC_m2) * (7.655692 - (262.41544 / total_persistence_H1)))` | `(7.655692 - 262.41544/total_persistence_H1)*exp(surface_charge_mC_m2) + (Z_GDS_A*Z_GDS_A*0.013083835 - potential_drop_V)/exp(interface_cutoff_A)` |
| 20 | 2.016886e-01 | 0.0217 | `((exp(0.079258956 * Z_GDS_A) - potential_drop_V) / (exp(interface_cutoff_A) - HBonds_per_Interfacial_Water)) + ((7.654656 - (262.4155 / total_persistence_H1)) * exp(surface_charge_mC_m2))` | `(7.654656 - 262.4155/total_persistence_H1)*exp(surface_charge_mC_m2) + (-potential_drop_V + exp(0.079258956*Z_GDS_A))/(-HBonds_per_Interfacial_Water + exp(interface_cutoff_A))` |

</details>

<details>
<summary><b>Run 3 (Seed: 44) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.3258475` | `exp(surface_charge_mC_m2) + 0.3258475` |
| 5 | 3.820069e-01 | 0.0636 | `mean_lifetime_H1 / (0.4243066 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.4243066 - surface_charge_mC_m2)` |
| 6 | 3.743782e-01 | 0.0202 | `(exp(surface_charge_mC_m2) * 0.06612622) * Z_GDS_A` | `exp(surface_charge_mC_m2)*0.06612622*Z_GDS_A` |
| 7 | 3.501288e-01 | 0.0670 | `(Z_GDS_A / (0.7734171 - surface_charge_mC_m2)) * 0.050968472` | `Z_GDS_A*0.050968472/(0.7734171 - surface_charge_mC_m2)` |
| 8 | 3.087462e-01 | 0.1258 | `(total_persistence_H1 + -34.10431) * (exp(surface_charge_mC_m2) / potential_drop_V)` | `(total_persistence_H1 - 34.10431)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 9 | 3.078438e-01 | 0.0029 | `(total_persistence_H1 - 34.074383) / (potential_drop_V - (surface_charge_mC_m2 * 12.395428))` | `(total_persistence_H1 - 1*34.074383)/(potential_drop_V - 12.395428*surface_charge_mC_m2)` |
| 10 | 2.779386e-01 | 0.1022 | `(E_Langevin_peak_Vnm + ((total_persistence_H1 - 36.288666) * exp(surface_charge_mC_m2))) / E_Poisson_peak_Vnm` | `(E_Langevin_peak_Vnm + (total_persistence_H1 - 1*36.288666)*exp(surface_charge_mC_m2))/E_Poisson_peak_Vnm` |
| 12 | 2.643007e-01 | 0.0252 | `(((total_persistence_H1 - 35.422195) * exp(surface_charge_mC_m2)) + (3.6848392 - interface_cutoff_A)) / potential_drop_V` | `(-interface_cutoff_A + (total_persistence_H1 - 1*35.422195)*exp(surface_charge_mC_m2) + 3.6848392)/potential_drop_V` |
| 13 | 2.591418e-01 | 0.0197 | `(((total_persistence_H1 - 35.097168) * exp(surface_charge_mC_m2)) + exp(2.123747 - interface_cutoff_A)) / potential_drop_V` | `((total_persistence_H1 - 1*35.097168)*exp(surface_charge_mC_m2) + exp(2.123747 - interface_cutoff_A))/potential_drop_V` |
| 14 | 2.564349e-01 | 0.0105 | `((Z_GDS_A / 27.570961) / interface_cutoff_A) + ((exp(surface_charge_mC_m2) * (total_persistence_H1 - 35.93991)) / potential_drop_V)` | `Z_GDS_A/(27.570961*interface_cutoff_A) + (total_persistence_H1 - 1*35.93991)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 15 | 2.296590e-01 | 0.1103 | `((exp(surface_charge_mC_m2) * (total_persistence_H1 + -35.1466)) + ((Z_GDS_A - 12.794798) / exp(interface_cutoff_A))) / potential_drop_V` | `((Z_GDS_A - 1*12.794798)/exp(interface_cutoff_A) + (total_persistence_H1 - 35.1466)*exp(surface_charge_mC_m2))/potential_drop_V` |
| 16 | 2.284980e-01 | 0.0051 | `((total_persistence_H1 + -35.64955) * (exp(surface_charge_mC_m2) / potential_drop_V)) + (((Z_GDS_A / interface_cutoff_A) - eps_eff_global) / 14.563493)` | `(Z_GDS_A/interface_cutoff_A - eps_eff_global)/14.563493 + (total_persistence_H1 - 35.64955)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 17 | 2.276600e-01 | 0.0037 | `(((Z_GDS_A - 14.563493) / exp(interface_cutoff_A - 0.34279606)) + (exp(surface_charge_mC_m2) * (total_persistence_H1 + -35.64955))) / potential_drop_V` | `((Z_GDS_A - 1*14.563493)/exp(interface_cutoff_A - 1*0.34279606) + (total_persistence_H1 - 35.64955)*exp(surface_charge_mC_m2))/potential_drop_V` |
| 18 | 2.150739e-01 | 0.0569 | `(((Z_GDS_A / n_features_H1) + -0.25275204) / (-1.586313 + interface_cutoff_A)) + ((total_persistence_H1 - 35.100624) * (exp(surface_charge_mC_m2) / potential_drop_V))` | `(Z_GDS_A/n_features_H1 - 0.25275204)/(interface_cutoff_A - 1.586313) + (total_persistence_H1 - 1*35.100624)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 20 | 2.136050e-01 | 0.0034 | `((exp(surface_charge_mC_m2) * (total_persistence_H1 - 34.489594)) / potential_drop_V) + (((Z_GDS_A / total_persistence_H1) + -0.49289793) / ((interface_cutoff_A - mean_lifetime_H1) + -0.9544834))` | `(Z_GDS_A/total_persistence_H1 - 0.49289793)/(interface_cutoff_A - mean_lifetime_H1 - 0.9544834) + (total_persistence_H1 - 1*34.489594)*exp(surface_charge_mC_m2)/potential_drop_V` |

</details>

<details>
<summary><b>Run 4 (Seed: 45) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420212e-01 | 0.0000 | `0.8371841` | `0.837184100000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584825` | `exp(surface_charge_mC_m2) + 0.32584825` |
| 5 | 3.820070e-01 | 0.0636 | `mean_lifetime_H1 / (0.42435429 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42435429 - surface_charge_mC_m2)` |
| 6 | 3.743782e-01 | 0.0202 | `(Z_GDS_A * exp(surface_charge_mC_m2)) * 0.06612809` | `Z_GDS_A*exp(surface_charge_mC_m2)*0.06612809` |
| 7 | 3.501290e-01 | 0.0670 | `(Z_GDS_A * -0.014405116) * (-4.5735226 - surface_charge_mC_m2)` | `Z_GDS_A*(-0.014405116)*(-surface_charge_mC_m2 - 4.5735226)` |
| 8 | 3.246915e-01 | 0.0754 | `(surface_charge_mC_m2 + 4.5970955) * log(total_persistence_H1 * 0.032952167)` | `(surface_charge_mC_m2 + 4.5970955)*log(0.032952167*total_persistence_H1)` |
| 9 | 3.181447e-01 | 0.0204 | `(-1.0517977 - (total_persistence_H1 * -0.03318812)) * (surface_charge_mC_m2 + 4.405386)` | `(surface_charge_mC_m2 + 4.405386)*(-(-0.03318812)*total_persistence_H1 - 1.0517977)` |
| 10 | 3.006856e-01 | 0.0564 | `((-5.62062 - (total_persistence_H1 * -0.16398007)) * exp(surface_charge_mC_m2)) + 0.23344444` | `(-(-0.16398007)*total_persistence_H1 - 5.62062)*exp(surface_charge_mC_m2) + 0.23344444` |
| 11 | 2.909878e-01 | 0.0328 | `0.37489203 + ((-1.837413 - (total_persistence_H1 * -0.052231632)) * (surface_charge_mC_m2 + 3.1633213))` | `(surface_charge_mC_m2 + 3.1633213)*(-(-0.052231632)*total_persistence_H1 - 1.837413) + 0.37489203` |
| 12 | 2.627827e-01 | 0.1020 | `(Z_GDS_A * (total_persistence_H1 + -26.623482)) / (exp(interface_cutoff_A - surface_charge_mC_m2) + 209.30603)` | `Z_GDS_A*(total_persistence_H1 - 26.623482)/(exp(interface_cutoff_A - surface_charge_mC_m2) + 209.30603)` |
| 13 | 2.484673e-01 | 0.0560 | `((total_persistence_H1 + -27.702719) - eps_eff_global) * (((interface_cutoff_A / tau_HB_fs) - 0.02324065) / -0.07205366)` | `(interface_cutoff_A/tau_HB_fs - 1*0.02324065)*(-eps_eff_global + total_persistence_H1 - 27.702719)/(-0.07205366)` |
| 14 | 2.468792e-01 | 0.0064 | `(Z_GDS_A * (total_persistence_H1 + (-24.809628 - potential_drop_V))) / (exp(interface_cutoff_A - surface_charge_mC_m2) + 159.52663)` | `Z_GDS_A*(-potential_drop_V + total_persistence_H1 - 24.809628)/(exp(interface_cutoff_A - surface_charge_mC_m2) + 159.52663)` |
| 15 | 2.381231e-01 | 0.0361 | `potential_drop_V * ((((interface_cutoff_A / tau_HB_fs) - 0.02369807) * ((total_persistence_H1 - eps_eff_global) + -27.531616)) / -0.3718794)` | `potential_drop_V*(interface_cutoff_A/tau_HB_fs - 1*0.02369807)*(-eps_eff_global + total_persistence_H1 - 27.531616)/(-0.3718794)` |
| 16 | 2.348724e-01 | 0.0137 | `(Z_GDS_A * (total_persistence_H1 + (mean_lifetime_H0 * (-5.368777 - potential_drop_V)))) / (exp(interface_cutoff_A - surface_charge_mC_m2) + n_hbonds)` | `Z_GDS_A*(mean_lifetime_H0*(-potential_drop_V - 5.368777) + total_persistence_H1)/(n_hbonds + exp(interface_cutoff_A - surface_charge_mC_m2))` |
| 17 | 2.281675e-01 | 0.0290 | `(((((total_persistence_H1 + -29.235224) - eps_eff_global) * ((interface_cutoff_A / tau_HB_fs) - 0.020650588)) * potential_drop_V) / -0.2762788) - -0.28068554` | `potential_drop_V*(interface_cutoff_A/tau_HB_fs - 1*0.020650588)*(-eps_eff_global + total_persistence_H1 - 29.235224)/(-0.2762788) - 1*(-0.28068554)` |
| 19 | 2.112975e-01 | 0.0384 | `((((total_persistence_H1 + (-30.62043 - eps_eff_global)) / (0.4255272 - mean_lifetime_H1)) * ((interface_cutoff_A / tau_HB_fs) - 0.018749313)) * potential_drop_V) - -0.44084284` | `potential_drop_V*(interface_cutoff_A/tau_HB_fs - 1*0.018749313)*(-eps_eff_global + total_persistence_H1 - 30.62043)/(0.4255272 - mean_lifetime_H1) - 1*(-0.44084284)` |

</details>

<details>
<summary><b>Run 5 (Seed: 46) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32575607` | `exp(surface_charge_mC_m2) + 0.32575607` |
| 5 | 3.820071e-01 | 0.0636 | `mean_lifetime_H1 / (0.42454898 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42454898 - surface_charge_mC_m2)` |
| 6 | 3.743782e-01 | 0.0202 | `(exp(surface_charge_mC_m2) * Z_GDS_A) * 0.06612349` | `exp(surface_charge_mC_m2)*Z_GDS_A*0.06612349` |
| 7 | 3.501288e-01 | 0.0670 | `(-0.050936986 / (surface_charge_mC_m2 + -0.77297467)) * Z_GDS_A` | `-0.050936986*Z_GDS_A/(surface_charge_mC_m2 - 0.77297467)` |
| 8 | 3.087462e-01 | 0.1258 | `(exp(surface_charge_mC_m2) * (total_persistence_H1 - 34.104343)) / potential_drop_V` | `(total_persistence_H1 - 1*34.104343)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 10 | 2.902293e-01 | 0.0309 | `(((total_persistence_H1 - 35.152237) / potential_drop_V) * exp(surface_charge_mC_m2)) - -0.19974615` | `-1*(-0.19974615) + (total_persistence_H1 - 1*35.152237)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 12 | 2.718488e-01 | 0.0327 | `exp(((surface_charge_mC_m2 * (eps_eff_global - 2.8457448)) + (-183.83409 / total_persistence_H1)) - -4.761193)` | `exp(surface_charge_mC_m2*(eps_eff_global - 1*2.8457448) - 1*(-4.761193) - 183.83409/total_persistence_H1)` |
| 13 | 2.591885e-01 | 0.0477 | `(exp(2.1446393 - interface_cutoff_A) - (exp(surface_charge_mC_m2) * (35.08288 - total_persistence_H1))) / potential_drop_V` | `(-(35.08288 - total_persistence_H1)*exp(surface_charge_mC_m2) + exp(2.1446393 - interface_cutoff_A))/potential_drop_V` |
| 14 | 2.478290e-01 | 0.0448 | `exp((surface_charge_mC_m2 * (eps_eff_global - 2.7814057)) + ((-276.65128 / (total_persistence_H1 + Z_GDS_A)) + 4.686717))` | `exp(surface_charge_mC_m2*(eps_eff_global - 1*2.7814057) + 4.686717 - 276.65128/(Z_GDS_A + total_persistence_H1))` |
| 16 | 2.360805e-01 | 0.0243 | `exp(((surface_charge_mC_m2 * (eps_eff_global - 2.6322062)) + 6.547874) + (-290.99316 / (Z_GDS_A + total_persistence_H1))) / potential_drop_V` | `exp(surface_charge_mC_m2*(eps_eff_global - 1*2.6322062) + 6.547874 - 290.99316/(Z_GDS_A + total_persistence_H1))/potential_drop_V` |
| 18 | 2.273973e-01 | 0.0187 | `exp((((clustering_coefficient + surface_charge_mC_m2) * (eps_eff_global - 2.64219)) + (-283.57523 / (Z_GDS_A + total_persistence_H1))) - -6.3771505) / potential_drop_V` | `exp((clustering_coefficient + surface_charge_mC_m2)*(eps_eff_global - 1*2.64219) - 1*(-6.3771505) - 283.57523/(Z_GDS_A + total_persistence_H1))/potential_drop_V` |
| 20 | 2.201342e-01 | 0.0162 | `exp((-532.866 / (total_persistence_H1 + (total_persistence_H1 + Z_GDS_A))) + (((surface_charge_mC_m2 + clustering_coefficient) * (eps_eff_global - 2.6840808)) - -6.9839134)) / potential_drop_V` | `exp((clustering_coefficient + surface_charge_mC_m2)*(eps_eff_global - 1*2.6840808) - 1*(-6.9839134) - 532.866/(Z_GDS_A + total_persistence_H1 + total_persistence_H1))/potential_drop_V` |

</details>

<details>
<summary><b>Run 6 (Seed: 47) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584783` | `exp(surface_charge_mC_m2) + 0.32584783` |
| 5 | 3.820070e-01 | 0.0636 | `mean_lifetime_H1 / (0.4242493 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.4242493 - surface_charge_mC_m2)` |
| 6 | 3.636950e-01 | 0.0491 | `-0.7081404 / (surface_charge_mC_m2 + log(mean_lifetime_H1))` | `-0.7081404/(surface_charge_mC_m2 + log(mean_lifetime_H1))` |
| 7 | 3.501289e-01 | 0.0380 | `Z_GDS_A * (0.051000636 / (0.77404046 - surface_charge_mC_m2))` | `Z_GDS_A*0.051000636/(0.77404046 - surface_charge_mC_m2)` |
| 8 | 3.265902e-01 | 0.0696 | `exp(surface_charge_mC_m2) * (-5.314451 + (total_persistence_H1 * 0.16235243))` | `(total_persistence_H1*0.16235243 - 5.314451)*exp(surface_charge_mC_m2)` |
| 9 | 3.124680e-01 | 0.0442 | `(((surface_charge_mC_m2 * interface_cutoff_A) + total_persistence_H1) * 0.086050086) - 2.1188066` | `(interface_cutoff_A*surface_charge_mC_m2 + total_persistence_H1)*0.086050086 - 1*2.1188066` |
| 10 | 3.000461e-01 | 0.0406 | `exp(((total_persistence_H1 + (surface_charge_mC_m2 * interface_cutoff_A)) * 0.104692526) - 4.046411)` | `exp((interface_cutoff_A*surface_charge_mC_m2 + total_persistence_H1)*0.104692526 - 1*4.046411)` |
| 11 | 2.807069e-01 | 0.0666 | `(total_persistence_H1 + -30.035378) * (((interface_cutoff_A * surface_charge_mC_m2) + 15.787491) / 123.96181)` | `(total_persistence_H1 - 30.035378)*(interface_cutoff_A*surface_charge_mC_m2 + 15.787491)/123.96181` |
| 13 | 2.674816e-01 | 0.0241 | `total_persistence_H1 * (Z_GDS_A * ((((interface_cutoff_A * surface_charge_mC_m2) * 2.4483372e-6) + 3.8157115e-5) * total_persistence_H1))` | `Z_GDS_A*total_persistence_H1*total_persistence_H1*(interface_cutoff_A*surface_charge_mC_m2*2.4483372e-6 + 3.8157115e-5)` |
| 14 | 2.567133e-01 | 0.0411 | `exp((((total_persistence_H1 + ((surface_charge_mC_m2 * interface_cutoff_A) * interface_cutoff_A)) + Z_GDS_A) * 0.055841226) - 3.204826)` | `exp((Z_GDS_A + interface_cutoff_A*interface_cutoff_A*surface_charge_mC_m2 + total_persistence_H1)*0.055841226 - 1*3.204826)` |
| 15 | 2.397387e-01 | 0.0684 | `(mean_lifetime_H0 + ((interface_cutoff_A - surface_charge_mC_m2) * -0.32499936)) + (eps_eff_interfacial * ((total_persistence_H1 * 0.033629056) + -1.5388421))` | `eps_eff_interfacial*(total_persistence_H1*0.033629056 - 1.5388421) + mean_lifetime_H0 + (interface_cutoff_A - surface_charge_mC_m2)*(-0.32499936)` |
| 17 | 2.241895e-01 | 0.0335 | `mean_lifetime_H0 + (((total_persistence_H1 * (interface_cutoff_A - surface_charge_mC_m2)) * -0.007954478) + (eps_eff_interfacial * ((-70.87915 / total_persistence_H1) + 1.5736076)))` | `eps_eff_interfacial*(1.5736076 - 70.87915/total_persistence_H1) + mean_lifetime_H0 + total_persistence_H1*(interface_cutoff_A - surface_charge_mC_m2)*(-0.007954478)` |
| 19 | 2.206251e-01 | 0.0080 | `((total_persistence_H1 * -0.008004764) * (interface_cutoff_A - surface_charge_mC_m2)) + (((eps_eff_interfacial * ((-41.647163 / total_persistence_H1) - -0.9275207)) / mean_lifetime_H1) + mean_lifetime_H0)` | `eps_eff_interfacial*(-1*(-0.9275207) - 41.647163/total_persistence_H1)/mean_lifetime_H1 + mean_lifetime_H0 + total_persistence_H1*(-0.008004764)*(interface_cutoff_A - surface_charge_mC_m2)` |

</details>

<details>
<summary><b>Run 7 (Seed: 48) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584766` | `exp(surface_charge_mC_m2) + 0.32584766` |
| 5 | 3.820072e-01 | 0.0636 | `mean_lifetime_H1 / (0.42461792 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42461792 - surface_charge_mC_m2)` |
| 6 | 3.743782e-01 | 0.0202 | `exp(surface_charge_mC_m2) * (Z_GDS_A * 0.06612859)` | `exp(surface_charge_mC_m2)*Z_GDS_A*0.06612859` |
| 7 | 3.501289e-01 | 0.0670 | `((-4.5737133 - surface_charge_mC_m2) * -0.014406239) * Z_GDS_A` | `(-surface_charge_mC_m2 - 4.5737133)*(-0.014406239)*Z_GDS_A` |
| 8 | 3.087462e-01 | 0.1258 | `(exp(surface_charge_mC_m2) * (total_persistence_H1 - 34.10448)) / potential_drop_V` | `(total_persistence_H1 - 1*34.10448)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 10 | 2.902289e-01 | 0.0309 | `((exp(surface_charge_mC_m2) * (total_persistence_H1 - 35.155144)) / potential_drop_V) - -0.20047693` | `-1*(-0.20047693) + (total_persistence_H1 - 1*35.155144)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 11 | 2.865183e-01 | 0.0129 | `Z_GDS_A * ((((surface_charge_mC_m2 * interface_cutoff_A) + total_persistence_H1) * 0.0038307554) - 0.09346465)` | `Z_GDS_A*((interface_cutoff_A*surface_charge_mC_m2 + total_persistence_H1)*0.0038307554 - 1*0.09346465)` |
| 12 | 2.699165e-01 | 0.0597 | `(cos_theta_peak / interface_cutoff_A) + (exp(surface_charge_mC_m2) * ((total_persistence_H1 - 35.0608) / potential_drop_V))` | `cos_theta_peak/interface_cutoff_A + (total_persistence_H1 - 1*35.0608)*exp(surface_charge_mC_m2)/potential_drop_V` |
| 13 | 2.591968e-01 | 0.0405 | `((8.225663 / exp(interface_cutoff_A)) + ((total_persistence_H1 - 35.12792) * exp(surface_charge_mC_m2))) / potential_drop_V` | `((total_persistence_H1 - 1*35.12792)*exp(surface_charge_mC_m2) + 8.225663/exp(interface_cutoff_A))/potential_drop_V` |
| 14 | 2.576452e-01 | 0.0060 | `(Z_GDS_A * exp(surface_charge_mC_m2 * (eps_eff_global + -2.8286173))) * ((total_persistence_H1 * 0.0051505887) - 0.14901112)` | `Z_GDS_A*(total_persistence_H1*0.0051505887 - 1*0.14901112)*exp(surface_charge_mC_m2*(eps_eff_global - 2.8286173))` |
| 15 | 2.209990e-01 | 0.1534 | `(((total_persistence_H1 * 0.3895988) + ((Z_GDS_A / eps_eff_global) - 15.522694)) / (interface_cutoff_A - surface_charge_mC_m2)) - mean_lifetime_H1` | `-mean_lifetime_H1 + (Z_GDS_A/eps_eff_global + total_persistence_H1*0.3895988 - 1*15.522694)/(interface_cutoff_A - surface_charge_mC_m2)` |
| 17 | 2.182444e-01 | 0.0063 | `(total_persistence_H1 * -0.015965099) + (((total_persistence_H1 * 0.3836897) + ((Z_GDS_A / eps_eff_global) - 15.271555)) / (interface_cutoff_A - surface_charge_mC_m2))` | `total_persistence_H1*(-0.015965099) + (Z_GDS_A/eps_eff_global + total_persistence_H1*0.3836897 - 1*15.271555)/(interface_cutoff_A - surface_charge_mC_m2)` |
| 18 | 2.083852e-01 | 0.0462 | `((((total_persistence_H1 * 0.35932466) - 10.911714) * exp(surface_charge_mC_m2)) + (((Z_GDS_A * mean_lifetime_H1) / eps_eff_global) - 3.290676)) / interface_cutoff_A` | `(Z_GDS_A*mean_lifetime_H1/eps_eff_global + (total_persistence_H1*0.35932466 - 1*10.911714)*exp(surface_charge_mC_m2) - 1*3.290676)/interface_cutoff_A` |
| 20 | 2.031044e-01 | 0.0128 | `((((Z_GDS_A * 0.5664434) / eps_eff_global) + ((((total_persistence_H1 * 0.37934598) - 11.611022) * exp(surface_charge_mC_m2)) - 3.7578065)) / interface_cutoff_A) + 0.24857049` | `0.24857049 + (Z_GDS_A*0.5664434/eps_eff_global + (total_persistence_H1*0.37934598 - 1*11.611022)*exp(surface_charge_mC_m2) - 1*3.7578065)/interface_cutoff_A` |

</details>

<details>
<summary><b>Run 8 (Seed: 49) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420212e-01 | 0.0000 | `0.8369672` | `0.836967200000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584774` | `exp(surface_charge_mC_m2) + 0.32584774` |
| 5 | 3.820073e-01 | 0.0636 | `mean_lifetime_H1 / (0.42454007 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42454007 - surface_charge_mC_m2)` |
| 6 | 3.636953e-01 | 0.0491 | `-0.7082528 / (surface_charge_mC_m2 + log(mean_lifetime_H1))` | `-0.7082528/(surface_charge_mC_m2 + log(mean_lifetime_H1))` |
| 7 | 3.501290e-01 | 0.0380 | `-0.051034983 / ((surface_charge_mC_m2 + -0.7744522) / Z_GDS_A)` | `-0.051034983*Z_GDS_A/(surface_charge_mC_m2 - 0.7744522)` |
| 8 | 3.219714e-01 | 0.0838 | `Z_GDS_A / (15.181644 - (exp(interface_cutoff_A) * surface_charge_mC_m2))` | `Z_GDS_A/(15.181644 - surface_charge_mC_m2*exp(interface_cutoff_A))` |
| 9 | 3.134631e-01 | 0.0268 | `((Z_GDS_A * mean_lifetime_H1) + (interface_cutoff_A * surface_charge_mC_m2)) * 0.106735244` | `(Z_GDS_A*mean_lifetime_H1 + interface_cutoff_A*surface_charge_mC_m2)*0.106735244` |
| 10 | 2.996287e-01 | 0.0451 | `(log(total_persistence_H1) + -3.4717584) * ((surface_charge_mC_m2 + 8.236845) - interface_cutoff_A)` | `(log(total_persistence_H1) - 3.4717584)*(-interface_cutoff_A + surface_charge_mC_m2 + 8.236845)` |
| 11 | 2.842164e-01 | 0.0528 | `(log(total_persistence_H1) + -3.451022) * ((surface_charge_mC_m2 * log(interface_cutoff_A)) + 5.406218)` | `(surface_charge_mC_m2*log(interface_cutoff_A) + 5.406218)*(log(total_persistence_H1) - 3.451022)` |
| 12 | 2.320569e-01 | 0.2028 | `((15.169744 / interface_cutoff_A) + surface_charge_mC_m2) * (log(total_persistence_H1 - eps_eff_interfacial) + -3.380613)` | `(surface_charge_mC_m2 + 15.169744/interface_cutoff_A)*(log(-eps_eff_interfacial + total_persistence_H1) - 3.380613)` |
| 14 | 2.219537e-01 | 0.0223 | `(log(total_persistence_H1 - eps_eff_interfacial) + -3.388827) * (((9.781837 / interface_cutoff_A) / mean_lifetime_H1) + surface_charge_mC_m2)` | `(surface_charge_mC_m2 + 9.781837/(interface_cutoff_A*mean_lifetime_H1))*(log(-eps_eff_interfacial + total_persistence_H1) - 3.388827)` |
| 15 | 2.151741e-01 | 0.0310 | `(((Z_GDS_A / exp(interface_cutoff_A)) + surface_charge_mC_m2) + 3.6100366) * (log(total_persistence_H1 - eps_eff_global) + -3.3234923)` | `(log(-eps_eff_global + total_persistence_H1) - 3.3234923)*(Z_GDS_A*exp(-interface_cutoff_A) + surface_charge_mC_m2 + 3.6100366)` |
| 17 | 2.078613e-01 | 0.0173 | `(exp((Z_GDS_A * 0.12464178) / interface_cutoff_A) + (surface_charge_mC_m2 + 1.9717705)) * (log(total_persistence_H1 - eps_eff_global) + -3.3076394)` | `(log(-eps_eff_global + total_persistence_H1) - 3.3076394)*(surface_charge_mC_m2 + exp(0.12464178*Z_GDS_A/interface_cutoff_A) + 1.9717705)` |
| 19 | 2.027868e-01 | 0.0124 | `(((2.3289256 + exp((Z_GDS_A * 0.109925404) - interface_cutoff_A)) / mean_lifetime_H1) + surface_charge_mC_m2) * (log(total_persistence_H1 - eps_eff_global) + -3.321725)` | `(surface_charge_mC_m2 + (exp(0.109925404*Z_GDS_A - interface_cutoff_A) + 2.3289256)/mean_lifetime_H1)*(log(-eps_eff_global + total_persistence_H1) - 3.321725)` |

</details>

<details>
<summary><b>Run 9 (Seed: 50) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070831e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32584798` | `exp(surface_charge_mC_m2) + 0.32584798` |
| 5 | 3.820071e-01 | 0.0636 | `mean_lifetime_H1 / (0.42428732 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42428732 - surface_charge_mC_m2)` |
| 6 | 3.636955e-01 | 0.0491 | `-0.7084506 / (log(mean_lifetime_H1) + surface_charge_mC_m2)` | `-0.7084506/(surface_charge_mC_m2 + log(mean_lifetime_H1))` |
| 7 | 3.501288e-01 | 0.0380 | `(surface_charge_mC_m2 - -4.573371) * (Z_GDS_A * 0.014408978)` | `(surface_charge_mC_m2 - 1*(-4.573371))*Z_GDS_A*0.014408978` |
| 8 | 3.246916e-01 | 0.0754 | `(surface_charge_mC_m2 - -4.597002) * log(total_persistence_H1 * 0.032956682)` | `(surface_charge_mC_m2 + 4.597002)*log(0.032956682*total_persistence_H1)` |
| 9 | 3.181465e-01 | 0.0204 | `(-4.413285 - surface_charge_mC_m2) * ((total_persistence_H1 * -0.033186506) + 1.052368)` | `(1.052368 + total_persistence_H1*(-0.033186506))*(-surface_charge_mC_m2 - 4.413285)` |
| 10 | 3.002785e-01 | 0.0578 | `(Z_GDS_A + exp((surface_charge_mC_m2 - -0.10890269) * total_persistence_H1)) * 0.012122298` | `(Z_GDS_A + exp(total_persistence_H1*(surface_charge_mC_m2 - 1*(-0.10890269))))*0.012122298` |
| 11 | 2.909948e-01 | 0.0314 | `((-3.1582537 - surface_charge_mC_m2) * ((total_persistence_H1 * -0.05276563) + 1.858514)) + 0.37263316` | `(1.858514 + total_persistence_H1*(-0.05276563))*(-surface_charge_mC_m2 - 3.1582537) + 0.37263316` |
| 12 | 2.795968e-01 | 0.0400 | `(-5.513397 - (log(interface_cutoff_A) * surface_charge_mC_m2)) * ((total_persistence_H1 * -0.02366741) + 0.71744514)` | `(0.71744514 - 0.02366741*total_persistence_H1)*(-surface_charge_mC_m2*log(interface_cutoff_A) - 5.513397)` |
| 13 | 2.334224e-01 | 0.1805 | `((-15.636066 / interface_cutoff_A) - surface_charge_mC_m2) * (((total_persistence_H1 - eps_eff_interfacial) * -0.025689416) + 0.7341628)` | `(0.7341628 + (-eps_eff_interfacial + total_persistence_H1)*(-0.025689416))*(-surface_charge_mC_m2 - 15.636066/interface_cutoff_A)` |
| 15 | 2.292307e-01 | 0.0091 | `0.31254065 + ((((total_persistence_H1 - eps_eff_global) * -0.035851814) + 1.0506294) * ((-11.509069 / interface_cutoff_A) - surface_charge_mC_m2))` | `(1.0506294 + (-eps_eff_global + total_persistence_H1)*(-0.035851814))*(-surface_charge_mC_m2 - 11.509069/interface_cutoff_A) + 0.31254065` |
| 16 | 2.288289e-01 | 0.0018 | `((log(mean_lifetime_H0) + ((total_persistence_H1 - eps_eff_global) * -0.036176387)) * ((-11.017741 / interface_cutoff_A) - surface_charge_mC_m2)) - -0.34449917` | `(-surface_charge_mC_m2 - 11.017741/interface_cutoff_A)*(0.036176387*eps_eff_global - 0.036176387*total_persistence_H1 + log(mean_lifetime_H0)) + 0.34449917` |
| 17 | 2.177602e-01 | 0.0496 | `(Z_GDS_A * 0.014408978) + ((((total_persistence_H1 - eps_eff_global) * -0.035851814) + 1.0506294) * ((-11.509069 / interface_cutoff_A) - surface_charge_mC_m2))` | `Z_GDS_A*0.014408978 + (1.0506294 + (-eps_eff_global + total_persistence_H1)*(-0.035851814))*(-surface_charge_mC_m2 - 11.509069/interface_cutoff_A)` |
| 18 | 2.170629e-01 | 0.0032 | `((exp(clustering_coefficient) - mean_lifetime_H1) * ((-15.516795 / interface_cutoff_A) - surface_charge_mC_m2)) * (((total_persistence_H1 - eps_eff_global) * -0.07786423) + 2.2326071)` | `(2.2326071 + (-eps_eff_global + total_persistence_H1)*(-0.07786423))*(-mean_lifetime_H1 + exp(clustering_coefficient))*(-surface_charge_mC_m2 - 15.516795/interface_cutoff_A)` |
| 19 | 2.152715e-01 | 0.0083 | `((((total_persistence_H1 - eps_eff_global) * -0.13629651) + 4.0493116) * (((-12.137628 / interface_cutoff_A) - surface_charge_mC_m2) * (0.9088452 - mean_lifetime_H1))) - -0.25828928` | `(0.9088452 - mean_lifetime_H1)*(4.0493116 + (-eps_eff_global + total_persistence_H1)*(-0.13629651))*(-surface_charge_mC_m2 - 12.137628/interface_cutoff_A) - 1*(-0.25828928)` |
| 20 | 2.136667e-01 | 0.0075 | `(((2.8142884 + (-0.095139585 * (total_persistence_H1 - eps_eff_global))) * ((-12.173803 / interface_cutoff_A) - surface_charge_mC_m2)) * (exp(clustering_coefficient) - mean_lifetime_H1)) - -0.25810847` | `(2.8142884 - 0.095139585*(-eps_eff_global + total_persistence_H1))*(-mean_lifetime_H1 + exp(clustering_coefficient))*(-surface_charge_mC_m2 - 12.173803/interface_cutoff_A) - 1*(-0.25810847)` |

</details>

<details>
<summary><b>Run 10 (Seed: 51) — Best Equation: `exp(surface_charge_mC_m2)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 7.420211e-01 | 0.0000 | `0.83718365` | `0.837183650000000` |
| 2 | 5.132790e-01 | 0.3686 | `exp(surface_charge_mC_m2)` | `exp(surface_charge_mC_m2)` |
| 4 | 4.070832e-01 | 0.1159 | `exp(surface_charge_mC_m2) + 0.32583785` | `exp(surface_charge_mC_m2) + 0.32583785` |
| 5 | 3.820070e-01 | 0.0636 | `mean_lifetime_H1 / (0.42450568 - surface_charge_mC_m2)` | `mean_lifetime_H1/(0.42450568 - surface_charge_mC_m2)` |
| 6 | 3.743782e-01 | 0.0202 | `(exp(surface_charge_mC_m2) * Z_GDS_A) / 15.123227` | `Z_GDS_A*exp(surface_charge_mC_m2)/15.123227` |
| 7 | 3.501289e-01 | 0.0670 | `((-4.573477 - surface_charge_mC_m2) * -0.014406015) * Z_GDS_A` | `(-surface_charge_mC_m2 - 4.573477)*(-0.014406015)*Z_GDS_A` |
| 8 | 3.219711e-01 | 0.0838 | `Z_GDS_A / (15.17507 - (surface_charge_mC_m2 * exp(interface_cutoff_A)))` | `Z_GDS_A/(15.17507 - surface_charge_mC_m2*exp(interface_cutoff_A))` |
| 9 | 3.181444e-01 | 0.0120 | `((surface_charge_mC_m2 + 4.4058733) * (31.711145 - total_persistence_H1)) * -0.033222433` | `(surface_charge_mC_m2 + 4.4058733)*(31.711145 - total_persistence_H1)*(-0.033222433)` |
| 10 | 2.996290e-01 | 0.0600 | `log(total_persistence_H1 / 32.194603) * (surface_charge_mC_m2 - (interface_cutoff_A + -8.235491))` | `(-interface_cutoff_A + surface_charge_mC_m2 + 8.235491)*log(0.031061106732703*total_persistence_H1)` |
| 11 | 2.900441e-01 | 0.0325 | `((surface_charge_mC_m2 + 3.298336) * (2.5009613 - (89.83313 / total_persistence_H1))) + 0.336372` | `(2.5009613 - 89.83313/total_persistence_H1)*(surface_charge_mC_m2 + 3.298336) + 0.336372` |
| 12 | 2.320737e-01 | 0.2230 | `((15.123227 / interface_cutoff_A) + surface_charge_mC_m2) * log((total_persistence_H1 - eps_eff_interfacial) / 29.36241)` | `(surface_charge_mC_m2 + 15.123227/interface_cutoff_A)*log(-0.03405714994103*eps_eff_interfacial + 0.03405714994103*total_persistence_H1)` |
| 14 | 2.263296e-01 | 0.0125 | `(surface_charge_mC_m2 + (15.546731 / interface_cutoff_A)) * log((E_Poisson_peak_Vnm + (total_persistence_H1 - eps_eff_interfacial)) / 32.824493)` | `(surface_charge_mC_m2 + 15.546731/interface_cutoff_A)*log(0.0304650554694021*E_Poisson_peak_Vnm - 0.0304650554694021*eps_eff_interfacial + 0.0304650554694021*total_persistence_H1)` |
| 16 | 1.980301e-01 | 0.0668 | `log((((Z_GDS_A * 0.40039098) + total_persistence_H1) - eps_eff_interfacial) * 0.027083166) * (surface_charge_mC_m2 + (15.977694 / interface_cutoff_A))` | `(surface_charge_mC_m2 + 15.977694/interface_cutoff_A)*log(0.0108438553762427*Z_GDS_A - 0.027083166*eps_eff_interfacial + 0.027083166*total_persistence_H1)` |
| 18 | 1.909734e-01 | 0.0181 | `((15.209007 / interface_cutoff_A) + surface_charge_mC_m2) * log((((Z_GDS_A * 0.011886405) * Z_GDS_A) + (total_persistence_H1 - eps_eff_interfacial)) / 34.07365)` | `(surface_charge_mC_m2 + 15.209007/interface_cutoff_A)*log(0.000348844488336295*Z_GDS_A**2 - 0.0293481913443379*eps_eff_interfacial + 0.0293481913443379*total_persistence_H1)` |
| 20 | 1.758735e-01 | 0.0412 | `((interface_cutoff_A + -7.9587264) - surface_charge_mC_m2) * log(43.690678 / ((total_persistence_H1 + Z_GDS_A) - (70.192154 / (Z_GDS_A + (eps_eff_interfacial * -1.750435)))))` | `(interface_cutoff_A - surface_charge_mC_m2 - 7.9587264)*log(43.690678/(Z_GDS_A + total_persistence_H1 - 70.192154/(Z_GDS_A - 1.750435*eps_eff_interfacial)))` |

</details>

