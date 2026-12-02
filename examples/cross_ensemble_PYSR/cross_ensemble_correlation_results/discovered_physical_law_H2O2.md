# Cross-Ensemble Intrinsic Physical Law Discovery via PySR: `H2O2`

This report presents the robust analytical constitutive equations discovered across the full 6-system orthogonal state space (48006 production frames) using multi-run Symbolic Regression.

## 1. Experimental Settings
- **Target Property**: `H2O2`
- **Total Samples Pooled**: 48006 frames (W=1, S=1 across 6 AIMD systems)
- **Total Independent PySR Runs**: 10
- **Iterations Per Run**: 200
- **Candidate Physical Descriptors**: 25 features (`n_hbonds`, `betti_0`, `betti_1`, `euler_characteristic`, `clustering_coefficient`, `total_persistence_H0`, `total_persistence_H1`, `n_features_H0`, `n_features_H1`, `mean_lifetime_H0`, `mean_lifetime_H1`, `Z_GDS_A`, `N_Interfacial_Water`, `HBonds_per_Interfacial_Water`, `interface_cutoff_A`, `E_Langevin_peak_Vnm`, `E_Poisson_peak_Vnm`, `cos_theta_peak`, `eps_eff_interfacial`, `eps_eff_global`, `potential_drop_V`, `surface_charge_mC_m2`, `tau_HB_fs`, `LBHB_Fraction`, `state_1D2A`)

## 2. Robust Consensus Physical Laws (Voting Analysis)

| Rank | Discovered Analytical Law | Vote Count | Frequency | 
| :---: | :--- | :---: | :---: |
| 1 | `H2O2 = 0.0107*exp(interface_cutoff_A)` | 9/10 | 90.0% |
| 2 | `H2O2 = 0.0106734065535229*exp(interface_cutoff_A)` | 1/10 | 10.0% |

> [!IMPORTANT]
> **Consensus Physical Law Discovered:**
> $$H2O2 = 0.0107*exp(interface\_cutoff\_A)$$
> This mathematical form emerged with 9/10 consensus frequency across independent runs initialized from distinct random seeds.

## 3. Physical Descriptor Recurrence Stability Selection

| Physical Descriptor | Occurrence Count | Stability Score | Priority |
| :--- | :---: | :---: | :---: |
| `interface_cutoff_A` | 132/143 | 92.3% | High |
| `potential_drop_V` | 112/143 | 78.3% | High |
| `Z_GDS_A` | 51/143 | 35.7% | Medium |
| `betti_1` | 39/143 | 27.3% | Medium |
| `euler_characteristic` | 27/143 | 18.9% | Low |
| `mean_lifetime_H0` | 23/143 | 16.1% | Low |
| `HBonds_per_Interfacial_Water` | 12/143 | 8.4% | Low |
| `eps_eff_interfacial` | 9/143 | 6.3% | Low |
| `N_Interfacial_Water` | 7/143 | 4.9% | Low |
| `total_persistence_H0` | 5/143 | 3.5% | Low |
| `n_features_H0` | 4/143 | 2.8% | Low |
| `LBHB_Fraction` | 3/143 | 2.1% | Low |
| `E_Langevin_peak_Vnm` | 2/143 | 1.4% | Low |
| `eps_eff_global` | 2/143 | 1.4% | Low |
| `tau_HB_fs` | 2/143 | 1.4% | Low |
| `n_features_H1` | 1/143 | 0.7% | Low |
| `E_Poisson_peak_Vnm` | 1/143 | 0.7% | Low |
| `state_1D2A` | 1/143 | 0.7% | Low |

## 4. Pareto Front Details from All Independent Runs

<details>
<summary><b>Run 1 (Seed: 42) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878513` | `0.228785130000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908638` | `interface_cutoff_A*0.09908638` |
| 4 | 1.207260e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010696771` | `exp(interface_cutoff_A)*0.010696771` |
| 6 | 8.937860e-02 | 0.1503 | `(potential_drop_V * 0.0032283654) * exp(interface_cutoff_A)` | `potential_drop_V*0.0032283654*exp(interface_cutoff_A)` |
| 7 | 8.846629e-02 | 0.0103 | `exp(interface_cutoff_A) * (log(potential_drop_V) * 0.009681789)` | `0.009681789*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.113984e-02 | 0.0864 | `exp(potential_drop_V * (interface_cutoff_A + -2.590268)) * 0.0038588715` | `exp(potential_drop_V*(interface_cutoff_A - 2.590268))*0.0038588715` |
| 10 | 8.030683e-02 | 0.0052 | `exp(eps_eff_global * (interface_cutoff_A + ((-4.26095 / potential_drop_V) - mean_lifetime_H0)))` | `exp(eps_eff_global*(interface_cutoff_A - mean_lifetime_H0 - 4.26095/potential_drop_V))` |
| 12 | 7.863803e-02 | 0.0105 | `exp(((interface_cutoff_A - mean_lifetime_H0) * (betti_1 / 35.336823)) + (-8.736756 / potential_drop_V))` | `exp(betti_1*(interface_cutoff_A - mean_lifetime_H0)/35.336823 - 8.736756/potential_drop_V)` |
| 14 | 7.856580e-02 | 0.0005 | `exp((-7.953245 / potential_drop_V) + ((betti_1 * (interface_cutoff_A - mean_lifetime_H0)) / 39.06165)) - 0.016057458` | `exp(betti_1*(interface_cutoff_A - mean_lifetime_H0)/39.06165 - 7.953245/potential_drop_V) - 1*0.016057458` |
| 16 | 7.815163e-02 | 0.0026 | `(betti_1 - Z_GDS_A) * (exp(mean_lifetime_H0 * ((interface_cutoff_A + (-4.6365705 / potential_drop_V)) - mean_lifetime_H0)) / 35.298855)` | `(-Z_GDS_A + betti_1)*exp(mean_lifetime_H0*(interface_cutoff_A - mean_lifetime_H0 - 4.6365705/potential_drop_V))/35.298855` |
| 18 | 7.800730e-02 | 0.0009 | `(exp((interface_cutoff_A + ((-4.4907126 / potential_drop_V) - mean_lifetime_H0)) * interface_cutoff_A) / (HBonds_per_Interfacial_Water + 32.667156)) * (betti_1 - Z_GDS_A)` | `(-Z_GDS_A + betti_1)*exp(interface_cutoff_A*(interface_cutoff_A - mean_lifetime_H0 - 4.4907126/potential_drop_V))/(HBonds_per_Interfacial_Water + 32.667156)` |
| 19 | 7.787394e-02 | 0.0017 | `(betti_1 - Z_GDS_A) * (exp(interface_cutoff_A * ((interface_cutoff_A + (-4.52971 / potential_drop_V)) - mean_lifetime_H0)) / (exp(HBonds_per_Interfacial_Water) + 28.167065))` | `(-Z_GDS_A + betti_1)*exp(interface_cutoff_A*(interface_cutoff_A - mean_lifetime_H0 - 4.52971/potential_drop_V))/(exp(HBonds_per_Interfacial_Water) + 28.167065)` |
| 20 | 7.771134e-02 | 0.0021 | `(exp(mean_lifetime_H0 * (interface_cutoff_A + ((-4.724155 / potential_drop_V) - mean_lifetime_H0))) * (betti_1 - Z_GDS_A)) / ((N_Interfacial_Water / state_1D2A) + 30.947165)` | `(-Z_GDS_A + betti_1)*exp(mean_lifetime_H0*(interface_cutoff_A - mean_lifetime_H0 - 4.724155/potential_drop_V))/(N_Interfacial_Water/state_1D2A + 30.947165)` |

</details>

<details>
<summary><b>Run 2 (Seed: 43) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878593` | `0.228785930000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908622` | `interface_cutoff_A*0.09908622` |
| 4 | 1.207260e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.0107058035` | `exp(interface_cutoff_A)*0.0107058035` |
| 6 | 8.937860e-02 | 0.1503 | `(exp(interface_cutoff_A) * potential_drop_V) * 0.0032300118` | `exp(interface_cutoff_A)*potential_drop_V*0.0032300118` |
| 7 | 8.846629e-02 | 0.0103 | `exp(interface_cutoff_A) * (log(potential_drop_V) * 0.009680049)` | `0.009680049*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.303155e-02 | 0.0634 | `((exp(interface_cutoff_A) * 0.0040177307) * potential_drop_V) - 0.12106342` | `exp(interface_cutoff_A)*0.0040177307*potential_drop_V - 1*0.12106342` |
| 9 | 8.261034e-02 | 0.0051 | `(potential_drop_V - E_Langevin_peak_Vnm) * ((interface_cutoff_A * 0.10030376) - 0.17796691)` | `(-E_Langevin_peak_Vnm + potential_drop_V)*(interface_cutoff_A*0.10030376 - 1*0.17796691)` |
| 10 | 8.106511e-02 | 0.0189 | `(exp(interface_cutoff_A) * ((potential_drop_V * interface_cutoff_A) - 5.573793)) * 0.0013781865` | `exp(interface_cutoff_A)*(interface_cutoff_A*potential_drop_V - 1*5.573793)*0.0013781865` |
| 11 | 8.098588e-02 | 0.0010 | `(((potential_drop_V * log(interface_cutoff_A)) * 0.0039060279) - 0.007538646) * exp(interface_cutoff_A)` | `(0.0039060279*potential_drop_V*log(interface_cutoff_A) - 0.007538646)*exp(interface_cutoff_A)` |
| 12 | 7.937501e-02 | 0.0201 | `(((euler_characteristic * potential_drop_V) * -9.5253126e-5) - 0.008745922) * (exp(interface_cutoff_A) + -5.299189)` | `(euler_characteristic*potential_drop_V*(-9.5253126e-5) - 1*0.008745922)*(exp(interface_cutoff_A) - 5.299189)` |
| 14 | 7.885952e-02 | 0.0033 | `exp(interface_cutoff_A) * ((euler_characteristic * -2.2533566e-5) * ((potential_drop_V * interface_cutoff_A) - (Z_GDS_A * 0.24587041)))` | `exp(interface_cutoff_A)*euler_characteristic*(-2.2533566e-5)*(-0.24587041*Z_GDS_A + interface_cutoff_A*potential_drop_V)` |
| 15 | 7.880032e-02 | 0.0008 | `exp(interface_cutoff_A) * ((log(interface_cutoff_A) * ((euler_characteristic * -6.265655e-5) * potential_drop_V)) - (Z_GDS_A * 0.00032572172))` | `(-0.00032572172*Z_GDS_A - 6.265655e-5*euler_characteristic*potential_drop_V*log(interface_cutoff_A))*exp(interface_cutoff_A)` |
| 16 | 7.840547e-02 | 0.0050 | `(((potential_drop_V - (interface_cutoff_A * (Z_GDS_A / betti_1))) * exp(interface_cutoff_A * 1.4323274)) - N_Interfacial_Water) * 0.0010703034` | `(-N_Interfacial_Water + (-Z_GDS_A*interface_cutoff_A/betti_1 + potential_drop_V)*exp(interface_cutoff_A*1.4323274))*0.0010703034` |
| 17 | 7.836830e-02 | 0.0005 | `(interface_cutoff_A + -1.948242) * (((potential_drop_V * 0.0009161057) * ((interface_cutoff_A + -1.6593771) * betti_1)) - (Z_GDS_A * 0.007412833))` | `(interface_cutoff_A - 1.948242)*(-0.007412833*Z_GDS_A + potential_drop_V*0.0009161057*(interface_cutoff_A - 1.6593771)*betti_1)` |
| 18 | 7.818051e-02 | 0.0024 | `(((potential_drop_V - (interface_cutoff_A * (Z_GDS_A / betti_1))) * (exp(interface_cutoff_A * 1.3894666) - 4.501101)) - N_Interfacial_Water) * 0.0013079144` | `(-N_Interfacial_Water + (-Z_GDS_A*interface_cutoff_A/betti_1 + potential_drop_V)*(exp(interface_cutoff_A*1.3894666) - 1*4.501101))*0.0013079144` |
| 19 | 7.812267e-02 | 0.0007 | `(((potential_drop_V - (Z_GDS_A * (interface_cutoff_A / betti_1))) * (exp(interface_cutoff_A * 1.4025096) - exp(HBonds_per_Interfacial_Water))) - N_Interfacial_Water) * 0.001244057` | `(-N_Interfacial_Water + (-Z_GDS_A*interface_cutoff_A/betti_1 + potential_drop_V)*(-exp(HBonds_per_Interfacial_Water) + exp(interface_cutoff_A*1.4025096)))*0.001244057` |
| 20 | 7.801527e-02 | 0.0014 | `(((potential_drop_V - ((interface_cutoff_A + (N_Interfacial_Water / n_features_H1)) * (Z_GDS_A / betti_1))) * exp(interface_cutoff_A * 1.5581903)) * 0.0006987624) - 0.026284715` | `(-Z_GDS_A*(N_Interfacial_Water/n_features_H1 + interface_cutoff_A)/betti_1 + potential_drop_V)*exp(interface_cutoff_A*1.5581903)*0.0006987624 - 1*0.026284715` |

</details>

<details>
<summary><b>Run 3 (Seed: 44) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878592` | `0.228785920000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908602` | `interface_cutoff_A*0.09908602` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010704761` | `exp(interface_cutoff_A)*0.010704761` |
| 6 | 8.937860e-02 | 0.1503 | `(exp(interface_cutoff_A) * potential_drop_V) * 0.0032300137` | `exp(interface_cutoff_A)*potential_drop_V*0.0032300137` |
| 7 | 8.846631e-02 | 0.0103 | `(exp(interface_cutoff_A) * 0.009683924) * log(potential_drop_V)` | `0.009683924*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.111171e-02 | 0.0868 | `exp(potential_drop_V + (interface_cutoff_A / 0.26814306)) * 5.6574825e-9` | `exp(interface_cutoff_A/0.26814306 + potential_drop_V)*5.6574825e-9` |
| 9 | 8.111168e-02 | 0.0000 | `(exp(potential_drop_V) * exp(interface_cutoff_A / 0.26814306)) * 5.6578098e-9` | `exp(potential_drop_V)*exp(interface_cutoff_A/0.26814306)*5.6578098e-9` |
| 10 | 8.094678e-02 | 0.0020 | `exp((interface_cutoff_A + (-5.1606836 / potential_drop_V)) * 1.875706) * 0.0051881536` | `exp((interface_cutoff_A - 5.1606836/potential_drop_V)*1.875706)*0.0051881536` |
| 11 | 7.962444e-02 | 0.0165 | `((euler_characteristic * exp(interface_cutoff_A / 0.27155223)) * -1.082514e-10) * exp(potential_drop_V)` | `euler_characteristic*exp(interface_cutoff_A/0.27155223)*(-1.082514e-10)*exp(potential_drop_V)` |
| 12 | 7.937071e-02 | 0.0032 | `(-0.008811835 - (potential_drop_V * (betti_1 * -9.4346426e-5))) * (exp(interface_cutoff_A) - 5.4496036)` | `(-(-9.4346426e-5)*betti_1*potential_drop_V - 0.008811835)*(exp(interface_cutoff_A) - 1*5.4496036)` |
| 13 | 7.922379e-02 | 0.0019 | `(exp(potential_drop_V - (Z_GDS_A / betti_1)) * 7.218262e-9) * exp(interface_cutoff_A / 0.2656759)` | `exp(-Z_GDS_A/betti_1 + potential_drop_V)*7.218262e-9*exp(interface_cutoff_A/0.2656759)` |
| 14 | 7.866389e-02 | 0.0071 | `((betti_1 - Z_GDS_A) * (1.4292502 - potential_drop_V)) * ((exp(interface_cutoff_A) - 5.854097) * -0.00014966019)` | `(-Z_GDS_A + betti_1)*(1.4292502 - potential_drop_V)*(exp(interface_cutoff_A) - 1*5.854097)*(-0.00014966019)` |
| 15 | 7.827260e-02 | 0.0050 | `((1.4503163 - potential_drop_V) * (exp(interface_cutoff_A) - exp(HBonds_per_Interfacial_Water))) * ((betti_1 - Z_GDS_A) * -0.00014826922)` | `(1.4503163 - potential_drop_V)*(-exp(HBonds_per_Interfacial_Water) + exp(interface_cutoff_A))*(-Z_GDS_A + betti_1)*(-0.00014826922)` |
| 16 | 7.826275e-02 | 0.0001 | `(1.4184215 - potential_drop_V) * ((((betti_1 - Z_GDS_A) * -0.00015285618) * (exp(interface_cutoff_A) - 10.237018)) + -0.028624903)` | `(1.4184215 - potential_drop_V)*((-Z_GDS_A + betti_1)*(-0.00015285618)*(exp(interface_cutoff_A) - 1*10.237018) - 0.028624903)` |
| 17 | 7.825506e-02 | 0.0001 | `(exp(potential_drop_V - ((Z_GDS_A * (interface_cutoff_A - eps_eff_interfacial)) / betti_1)) * 2.7702539e-8) * exp(interface_cutoff_A / 0.28726116)` | `exp(-Z_GDS_A*(-eps_eff_interfacial + interface_cutoff_A)/betti_1 + potential_drop_V)*2.7702539e-8*exp(interface_cutoff_A/0.28726116)` |
| 18 | 7.814296e-02 | 0.0014 | `(((exp(interface_cutoff_A) - ((betti_1 - Z_GDS_A) * 0.13875143)) * -0.00014840454) * (1.4162719 - potential_drop_V)) * (betti_1 - Z_GDS_A)` | `(-0.13875143*(-Z_GDS_A + betti_1) + exp(interface_cutoff_A))*(-0.00014840454)*(1.4162719 - potential_drop_V)*(-Z_GDS_A + betti_1)` |
| 19 | 7.802732e-02 | 0.0015 | `(exp(potential_drop_V - ((Z_GDS_A * (interface_cutoff_A - eps_eff_interfacial)) / (betti_1 - eps_eff_global))) * exp(interface_cutoff_A / 0.28282088)) * 2.3519293e-8` | `exp(-Z_GDS_A*(-eps_eff_interfacial + interface_cutoff_A)/(betti_1 - eps_eff_global) + potential_drop_V)*exp(interface_cutoff_A/0.28282088)*2.3519293e-8` |
| 20 | 7.795470e-02 | 0.0009 | `(potential_drop_V - (Z_GDS_A / ((betti_1 / interface_cutoff_A) - HBonds_per_Interfacial_Water))) * (exp(interface_cutoff_A / 0.4830307) * ((LBHB_Fraction + -0.009318395) * -0.012912996))` | `(-Z_GDS_A/(-HBonds_per_Interfacial_Water + betti_1/interface_cutoff_A) + potential_drop_V)*exp(interface_cutoff_A/0.4830307)*(LBHB_Fraction - 0.009318395)*(-0.012912996)` |

</details>

<details>
<summary><b>Run 4 (Seed: 45) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878584` | `0.228785840000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09909601` | `interface_cutoff_A*0.09909601` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010699358` | `exp(interface_cutoff_A)*0.010699358` |
| 6 | 8.937858e-02 | 0.1503 | `exp(interface_cutoff_A) * (potential_drop_V * 0.00322847)` | `exp(interface_cutoff_A)*potential_drop_V*0.00322847` |
| 7 | 8.846631e-02 | 0.0103 | `log(potential_drop_V) * (exp(interface_cutoff_A) * 0.009680386)` | `0.009680386*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.303159e-02 | 0.0634 | `((exp(interface_cutoff_A) * potential_drop_V) * 0.0040154527) - 0.12094964` | `exp(interface_cutoff_A)*potential_drop_V*0.0040154527 - 1*0.12094964` |
| 9 | 8.261032e-02 | 0.0051 | `(-0.17784256 - (interface_cutoff_A * -0.10022726)) * (potential_drop_V - E_Langevin_peak_Vnm)` | `(-E_Langevin_peak_Vnm + potential_drop_V)*(-(-0.10022726)*interface_cutoff_A - 0.17784256)` |
| 10 | 8.106518e-02 | 0.0189 | `((potential_drop_V * (interface_cutoff_A / 726.43317)) + -0.0076557593) * exp(interface_cutoff_A)` | `(interface_cutoff_A*potential_drop_V/726.43317 - 0.0076557593)*exp(interface_cutoff_A)` |
| 11 | 8.098590e-02 | 0.0010 | `((log(interface_cutoff_A) * (potential_drop_V * 0.003900074)) - 0.0075162724) * exp(interface_cutoff_A)` | `(0.003900074*potential_drop_V*log(interface_cutoff_A) - 0.0075162724)*exp(interface_cutoff_A)` |
| 12 | 7.970941e-02 | 0.0159 | `((potential_drop_V * (interface_cutoff_A / 704.8823)) - (Z_GDS_A * 0.0003504153)) * exp(interface_cutoff_A)` | `(-0.0003504153*Z_GDS_A + interface_cutoff_A*potential_drop_V/704.8823)*exp(interface_cutoff_A)` |
| 13 | 7.920639e-02 | 0.0063 | `(exp(interface_cutoff_A) * 0.00033714308) * (((potential_drop_V * log(betti_1)) * interface_cutoff_A) - Z_GDS_A)` | `0.00033714308*(-Z_GDS_A + interface_cutoff_A*potential_drop_V*log(betti_1))*exp(interface_cutoff_A)` |
| 14 | 7.898655e-02 | 0.0028 | `((interface_cutoff_A * (potential_drop_V / 705.6862)) - (Z_GDS_A * (0.022138668 / betti_1))) * exp(interface_cutoff_A)` | `(-0.022138668*Z_GDS_A/betti_1 + interface_cutoff_A*potential_drop_V/705.6862)*exp(interface_cutoff_A)` |
| 15 | 7.882138e-02 | 0.0021 | `((exp(interface_cutoff_A) * 0.00037837253) - LBHB_Fraction) * ((log(betti_1) * (potential_drop_V * interface_cutoff_A)) - Z_GDS_A)` | `(-LBHB_Fraction + 0.00037837253*exp(interface_cutoff_A))*(-Z_GDS_A + interface_cutoff_A*potential_drop_V*log(betti_1))` |
| 16 | 7.861845e-02 | 0.0026 | `(interface_cutoff_A + -1.490479) * (exp(interface_cutoff_A) * ((potential_drop_V / total_persistence_H0) - ((Z_GDS_A / euler_characteristic) * -0.00957429)))` | `(interface_cutoff_A - 1.490479)*(-(-0.00957429)*Z_GDS_A/euler_characteristic + potential_drop_V/total_persistence_H0)*exp(interface_cutoff_A)` |
| 18 | 7.816335e-02 | 0.0029 | `((potential_drop_V * (interface_cutoff_A * 0.0014524398)) - (Z_GDS_A * (Z_GDS_A * ((N_Interfacial_Water * 1.3165399e-7) - -1.1807877e-5)))) * exp(interface_cutoff_A)` | `(-Z_GDS_A*Z_GDS_A*(N_Interfacial_Water*1.3165399e-7 - 1*(-1.1807877e-5)) + potential_drop_V*interface_cutoff_A*0.0014524398)*exp(interface_cutoff_A)` |
| 20 | 7.772627e-02 | 0.0028 | `((interface_cutoff_A * (potential_drop_V * 0.0014378531)) - (Z_GDS_A * (((N_Interfacial_Water * 1.8339671e-7) - (Z_GDS_A * -4.0371887e-7)) * Z_GDS_A))) * exp(interface_cutoff_A)` | `(-Z_GDS_A*Z_GDS_A*(N_Interfacial_Water*1.8339671e-7 - (-4.0371887e-7)*Z_GDS_A) + interface_cutoff_A*potential_drop_V*0.0014378531)*exp(interface_cutoff_A)` |

</details>

<details>
<summary><b>Run 5 (Seed: 46) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878595` | `0.228785950000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908602` | `interface_cutoff_A*0.09908602` |
| 4 | 1.207260e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.01070452` | `exp(interface_cutoff_A)*0.01070452` |
| 6 | 8.937860e-02 | 0.1503 | `potential_drop_V * (exp(interface_cutoff_A) * 0.003230012)` | `potential_drop_V*exp(interface_cutoff_A)*0.003230012` |
| 7 | 8.846629e-02 | 0.0103 | `(exp(interface_cutoff_A) * 0.009680585) * log(potential_drop_V)` | `0.009680585*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.303158e-02 | 0.0634 | `(exp(interface_cutoff_A) * (potential_drop_V * 0.0040198197)) - 0.12130997` | `exp(interface_cutoff_A)*potential_drop_V*0.0040198197 - 1*0.12130997` |
| 9 | 8.201317e-02 | 0.0123 | `(interface_cutoff_A + -1.783515) * ((-0.7717736 / potential_drop_V) + 0.5132326)` | `(0.5132326 - 0.7717736/potential_drop_V)*(interface_cutoff_A - 1.783515)` |
| 10 | 8.049852e-02 | 0.0186 | `exp((((4.57264 / potential_drop_V) + mean_lifetime_H0) - interface_cutoff_A) / -0.42003855)` | `exp((-interface_cutoff_A + mean_lifetime_H0 + 4.57264/potential_drop_V)/(-0.42003855))` |
| 12 | 7.987457e-02 | 0.0039 | `exp((((4.592469 / potential_drop_V) + mean_lifetime_H0) - interface_cutoff_A) / (euler_characteristic / n_features_H0))` | `exp((-interface_cutoff_A + mean_lifetime_H0 + 4.592469/potential_drop_V)/((euler_characteristic/n_features_H0)))` |
| 14 | 7.880294e-02 | 0.0068 | `exp((((mean_lifetime_H0 + (4.6755633 / potential_drop_V)) - interface_cutoff_A) / (euler_characteristic / total_persistence_H0)) - -0.90735286)` | `exp(-1*(-0.90735286) + (-interface_cutoff_A + mean_lifetime_H0 + 4.6755633/potential_drop_V)/((euler_characteristic/total_persistence_H0)))` |
| 16 | 7.806861e-02 | 0.0047 | `exp((((4.6597185 / potential_drop_V) + (mean_lifetime_H0 - interface_cutoff_A)) / ((Z_GDS_A + euler_characteristic) / n_features_H0)) + 0.32062703)` | `exp(0.32062703 + (-interface_cutoff_A + mean_lifetime_H0 + 4.6597185/potential_drop_V)/(((Z_GDS_A + euler_characteristic)/n_features_H0)))` |
| 18 | 7.795278e-02 | 0.0007 | `exp(((mean_lifetime_H0 - interface_cutoff_A) + (4.678454 / potential_drop_V)) / ((euler_characteristic + (HBonds_per_Interfacial_Water + Z_GDS_A)) / n_features_H0)) * 1.4376003` | `exp((-interface_cutoff_A + mean_lifetime_H0 + 4.678454/potential_drop_V)/(((HBonds_per_Interfacial_Water + Z_GDS_A + euler_characteristic)/n_features_H0)))*1.4376003` |
| 20 | 7.780629e-02 | 0.0009 | `exp((mean_lifetime_H0 + ((4.6851635 / potential_drop_V) - interface_cutoff_A)) / ((Z_GDS_A + ((HBonds_per_Interfacial_Water * HBonds_per_Interfacial_Water) + euler_characteristic)) / n_features_H0)) * 1.479812` | `exp((-interface_cutoff_A + mean_lifetime_H0 + 4.6851635/potential_drop_V)/(((HBonds_per_Interfacial_Water*HBonds_per_Interfacial_Water + Z_GDS_A + euler_characteristic)/n_features_H0)))*1.479812` |

</details>

<details>
<summary><b>Run 6 (Seed: 47) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878587` | `0.228785870000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.099086374` | `interface_cutoff_A*0.099086374` |
| 4 | 1.207260e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010704458` | `exp(interface_cutoff_A)*0.010704458` |
| 6 | 8.937861e-02 | 0.1503 | `(exp(interface_cutoff_A) * 0.0032297033) * potential_drop_V` | `exp(interface_cutoff_A)*0.0032297033*potential_drop_V` |
| 7 | 8.846629e-02 | 0.0103 | `exp(interface_cutoff_A) * (log(potential_drop_V) * 0.009679104)` | `0.009679104*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.114028e-02 | 0.0864 | `0.0038956858 / exp(potential_drop_V * (2.5923502 - interface_cutoff_A))` | `0.0038956858/exp(potential_drop_V*(2.5923502 - interface_cutoff_A))` |
| 10 | 7.964554e-02 | 0.0093 | `(euler_characteristic / exp(potential_drop_V * (2.5738869 - interface_cutoff_A))) * -5.7492434e-5` | `euler_characteristic*(-5.7492434e-5)/exp(potential_drop_V*(2.5738869 - interface_cutoff_A))` |
| 12 | 7.847609e-02 | 0.0074 | `((euler_characteristic + Z_GDS_A) / exp((2.5850205 - interface_cutoff_A) * potential_drop_V)) * -9.634127e-5` | `(Z_GDS_A + euler_characteristic)*(-9.634127e-5)/exp(potential_drop_V*(2.5850205 - interface_cutoff_A))` |
| 14 | 7.832930e-02 | 0.0009 | `((euler_characteristic + Z_GDS_A) * -0.00015768613) / exp(potential_drop_V * (mean_lifetime_H0 + (-0.19476305 - interface_cutoff_A)))` | `(Z_GDS_A + euler_characteristic)*(-0.00015768613)/exp(potential_drop_V*(-interface_cutoff_A + mean_lifetime_H0 - 0.19476305))` |
| 15 | 7.818653e-02 | 0.0018 | `(((Z_GDS_A + euler_characteristic) / exp(potential_drop_V * (2.5927582 - interface_cutoff_A))) - exp(potential_drop_V)) * -9.7958655e-5` | `((Z_GDS_A + euler_characteristic)/exp(potential_drop_V*(2.5927582 - interface_cutoff_A)) - exp(potential_drop_V))*(-9.7958655e-5)` |
| 16 | 7.818449e-02 | 0.0000 | `(((euler_characteristic + -10.184183) + Z_GDS_A) / exp(((mean_lifetime_H0 - interface_cutoff_A) + -0.19241576) * potential_drop_V)) * -0.00012706734` | `(Z_GDS_A + euler_characteristic - 10.184183)*(-0.00012706734)/exp(potential_drop_V*(-interface_cutoff_A + mean_lifetime_H0 - 0.19241576))` |
| 17 | 7.790881e-02 | 0.0035 | `(((Z_GDS_A + euler_characteristic) / exp(potential_drop_V * (2.5875096 - interface_cutoff_A))) - exp(eps_eff_interfacial - HBonds_per_Interfacial_Water)) * -9.721187e-5` | `((Z_GDS_A + euler_characteristic)/exp(potential_drop_V*(2.5875096 - interface_cutoff_A)) - exp(-HBonds_per_Interfacial_Water + eps_eff_interfacial))*(-9.721187e-5)` |
| 19 | 7.768126e-02 | 0.0015 | `((-9.7958655e-5 / exp(potential_drop_V * (2.5926602 - interface_cutoff_A))) - exp((Z_GDS_A + euler_characteristic) / potential_drop_V)) * (Z_GDS_A + euler_characteristic)` | `(Z_GDS_A + euler_characteristic)*(-exp((Z_GDS_A + euler_characteristic)/potential_drop_V) - 9.7958655e-5*exp(-potential_drop_V*(2.5926602 - interface_cutoff_A)))` |

</details>

<details>
<summary><b>Run 7 (Seed: 48) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878595` | `0.228785950000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908622` | `interface_cutoff_A*0.09908622` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.01069848` | `exp(interface_cutoff_A)*0.01069848` |
| 6 | 8.937862e-02 | 0.1503 | `potential_drop_V * (exp(interface_cutoff_A) * 0.003229232)` | `potential_drop_V*exp(interface_cutoff_A)*0.003229232` |
| 7 | 8.429612e-02 | 0.0585 | `-0.09727059 / ((eps_eff_interfacial * E_Poisson_peak_Vnm) - 8.999462)` | `-0.09727059/(E_Poisson_peak_Vnm*eps_eff_interfacial - 1*8.999462)` |
| 8 | 8.113988e-02 | 0.0382 | `0.0038487755 * exp((-2.5898376 + interface_cutoff_A) * potential_drop_V)` | `0.0038487755*exp(potential_drop_V*(interface_cutoff_A - 2.5898376))` |
| 10 | 8.051424e-02 | 0.0039 | `exp(potential_drop_V * ((interface_cutoff_A + 0.18542491) - mean_lifetime_H0)) * 0.0064585465` | `exp(potential_drop_V*(interface_cutoff_A - mean_lifetime_H0 + 0.18542491))*0.0064585465` |
| 12 | 7.937145e-02 | 0.0071 | `(0.0005227027 - (exp(interface_cutoff_A) * 9.582872e-5)) * ((euler_characteristic * potential_drop_V) + 91.87489)` | `(0.0005227027 - 9.582872e-5*exp(interface_cutoff_A))*(euler_characteristic*potential_drop_V + 91.87489)` |
| 13 | 7.935312e-02 | 0.0002 | `((exp(interface_cutoff_A) - log(tau_HB_fs)) * -9.5755706e-5) * ((potential_drop_V * euler_characteristic) + 92.165764)` | `(euler_characteristic*potential_drop_V + 92.165764)*(-9.5755706e-5*exp(interface_cutoff_A) + 9.5755706e-5*log(tau_HB_fs))` |
| 14 | 7.866001e-02 | 0.0088 | `(((-1.4343709 + potential_drop_V) * (5.750792 - exp(interface_cutoff_A))) * 0.00014920076) * (Z_GDS_A - betti_1)` | `(potential_drop_V - 1.4343709)*(5.750792 - exp(interface_cutoff_A))*0.00014920076*(Z_GDS_A - betti_1)` |
| 15 | 7.826792e-02 | 0.0050 | `(((exp(HBonds_per_Interfacial_Water) - exp(interface_cutoff_A)) * (potential_drop_V + -1.4543375)) * 0.00014761994) * (Z_GDS_A - betti_1)` | `(exp(HBonds_per_Interfacial_Water) - exp(interface_cutoff_A))*(potential_drop_V - 1.4543375)*0.00014761994*(Z_GDS_A - betti_1)` |
| 16 | 7.777140e-02 | 0.0064 | `(potential_drop_V + -1.4289926) * ((((betti_1 - Z_GDS_A) * -0.00014882987) * (17.306831 - exp(interface_cutoff_A))) - -0.070584975)` | `(potential_drop_V - 1.4289926)*((-Z_GDS_A + betti_1)*(-0.00014882987)*(17.306831 - exp(interface_cutoff_A)) - 1*(-0.070584975))` |
| 18 | 7.748695e-02 | 0.0018 | `(((Z_GDS_A - (betti_1 - potential_drop_V)) * ((17.445389 - exp(interface_cutoff_A)) * 0.00016998829)) - -0.071525164) * (potential_drop_V + -1.4685779)` | `(potential_drop_V - 1.4685779)*((Z_GDS_A - (betti_1 - potential_drop_V))*(17.445389 - exp(interface_cutoff_A))*0.00016998829 - 1*(-0.071525164))` |
| 20 | 7.733959e-02 | 0.0010 | `(potential_drop_V + -1.4819223) * (((17.444805 - exp(interface_cutoff_A)) * ((-0.22857976 / ((Z_GDS_A + potential_drop_V) - betti_1)) + -0.012715856)) - -0.07163377)` | `(potential_drop_V - 1.4819223)*((-0.012715856 - 0.22857976/(Z_GDS_A - betti_1 + potential_drop_V))*(17.444805 - exp(interface_cutoff_A)) - 1*(-0.07163377))` |

</details>

<details>
<summary><b>Run 8 (Seed: 49) — Best Equation: `0.0106734065535229*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878592` | `0.228785920000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.09908638` | `interface_cutoff_A*0.09908638` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A + -4.537655)` | `exp(interface_cutoff_A - 4.537655)` |
| 6 | 8.937860e-02 | 0.1503 | `(exp(interface_cutoff_A) * potential_drop_V) * 0.0032290106` | `exp(interface_cutoff_A)*potential_drop_V*0.0032290106` |
| 7 | 8.846632e-02 | 0.0103 | `exp(interface_cutoff_A + -4.6377516) * log(potential_drop_V)` | `0.00967943642448104*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.111174e-02 | 0.0868 | `exp((potential_drop_V + (interface_cutoff_A * 3.7346756)) + -19.010715)` | `exp(interface_cutoff_A*3.7346756 + potential_drop_V - 19.010715)` |
| 10 | 8.018541e-02 | 0.0057 | `exp((potential_drop_V + (mean_lifetime_H0 * -7.5634565)) + (interface_cutoff_A * 4.4967513))` | `exp(interface_cutoff_A*4.4967513 + mean_lifetime_H0*(-7.5634565) + potential_drop_V)` |
| 12 | 7.937796e-02 | 0.0051 | `exp(((potential_drop_V + interface_cutoff_A) - (euler_characteristic * 0.02330909)) - (38.18179 / interface_cutoff_A))` | `exp(-0.02330909*euler_characteristic + interface_cutoff_A + potential_drop_V - 38.18179/interface_cutoff_A)` |
| 14 | 7.911088e-02 | 0.0017 | `exp(((potential_drop_V * 1.1535693) + (eps_eff_interfacial - (betti_1 / -40.228825))) - (34.600037 / interface_cutoff_A))` | `exp(-betti_1/(-40.228825) + eps_eff_interfacial + potential_drop_V*1.1535693 - 34.600037/interface_cutoff_A)` |
| 16 | 7.878018e-02 | 0.0021 | `exp(((interface_cutoff_A + -3.1787157) - (mean_lifetime_H0 / (potential_drop_V - ((0.034742482 * euler_characteristic) + mean_lifetime_H0)))) * eps_eff_interfacial)` | `exp(eps_eff_interfacial*(interface_cutoff_A - mean_lifetime_H0/(potential_drop_V - (0.034742482*euler_characteristic + mean_lifetime_H0)) - 3.1787157))` |
| 18 | 7.841908e-02 | 0.0023 | `exp(((interface_cutoff_A - (mean_lifetime_H0 / ((potential_drop_V - (0.03233164 * euler_characteristic)) - mean_lifetime_H0))) + (mean_lifetime_H0 * -1.069406)) / 0.39763257)` | `exp((interface_cutoff_A + mean_lifetime_H0*(-1.069406) - mean_lifetime_H0/(-0.03233164*euler_characteristic - mean_lifetime_H0 + potential_drop_V))/0.39763257)` |
| 20 | 7.840250e-02 | 0.0001 | `exp(((interface_cutoff_A + (mean_lifetime_H0 * -1.069406)) - (mean_lifetime_H0 / ((potential_drop_V - (0.03208435 * euler_characteristic)) - mean_lifetime_H0))) / 0.39901578) - -0.0052518225` | `exp((interface_cutoff_A + mean_lifetime_H0*(-1.069406) - mean_lifetime_H0/(-0.03208435*euler_characteristic - mean_lifetime_H0 + potential_drop_V))/0.39901578) - 1*(-0.0052518225)` |

</details>

<details>
<summary><b>Run 9 (Seed: 50) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.2287859` | `0.228785900000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.099096` | `interface_cutoff_A*0.099096` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010703076` | `exp(interface_cutoff_A)*0.010703076` |
| 6 | 8.937862e-02 | 0.1503 | `(potential_drop_V * exp(interface_cutoff_A)) * 0.003230528` | `potential_drop_V*exp(interface_cutoff_A)*0.003230528` |
| 7 | 8.846628e-02 | 0.0103 | `(log(potential_drop_V) * 0.009681176) * exp(interface_cutoff_A)` | `0.009681176*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.113994e-02 | 0.0864 | `exp((interface_cutoff_A + -2.5913692) * potential_drop_V) * 0.003875679` | `exp(potential_drop_V*(interface_cutoff_A - 2.5913692))*0.003875679` |
| 10 | 8.051510e-02 | 0.0039 | `exp(((interface_cutoff_A - mean_lifetime_H0) + 0.18896021) * potential_drop_V) * 0.0063643376` | `exp(potential_drop_V*(interface_cutoff_A - mean_lifetime_H0 + 0.18896021))*0.0063643376` |
| 12 | 7.937132e-02 | 0.0072 | `(((potential_drop_V * euler_characteristic) * -9.5609255e-5) - 0.008753742) * (exp(interface_cutoff_A) - 5.4361672)` | `(potential_drop_V*euler_characteristic*(-9.5609255e-5) - 1*0.008753742)*(exp(interface_cutoff_A) - 1*5.4361672)` |
| 13 | 7.935312e-02 | 0.0002 | `(((euler_characteristic * -9.575139e-5) * potential_drop_V) - 0.008825004) * (exp(interface_cutoff_A) - log(tau_HB_fs))` | `(-9.575139e-5*euler_characteristic*potential_drop_V - 0.008825004)*(exp(interface_cutoff_A) - log(tau_HB_fs))` |
| 14 | 7.885955e-02 | 0.0062 | `((interface_cutoff_A * (potential_drop_V * -2.2518112e-5)) - (Z_GDS_A * -5.5322785e-6)) * (euler_characteristic * exp(interface_cutoff_A))` | `euler_characteristic*(-(-5.5322785e-6)*Z_GDS_A + interface_cutoff_A*potential_drop_V*(-2.2518112e-5))*exp(interface_cutoff_A)` |
| 16 | 7.855012e-02 | 0.0020 | `(((euler_characteristic * -2.222401e-5) * ((potential_drop_V * interface_cutoff_A) - (Z_GDS_A * 0.17405051))) - LBHB_Fraction) * exp(interface_cutoff_A)` | `(-LBHB_Fraction + euler_characteristic*(-2.222401e-5)*(-0.17405051*Z_GDS_A + interface_cutoff_A*potential_drop_V))*exp(interface_cutoff_A)` |
| 17 | 7.828479e-02 | 0.0034 | `(((interface_cutoff_A - 2.4701667) * (betti_1 - Z_GDS_A)) * ((potential_drop_V + -1.4696056) * (interface_cutoff_A - 1.8920492))) / total_persistence_H0` | `(-Z_GDS_A + betti_1)*(interface_cutoff_A - 1*1.8920492)*(interface_cutoff_A - 1*2.4701667)*(potential_drop_V - 1.4696056)/total_persistence_H0` |
| 18 | 7.771396e-02 | 0.0073 | `log(potential_drop_V + -0.51786333) * (((betti_1 - Z_GDS_A) * (((interface_cutoff_A - mean_lifetime_H0) / total_persistence_H0) * interface_cutoff_A)) - -0.19186138)` | `(interface_cutoff_A*(-Z_GDS_A + betti_1)*(interface_cutoff_A - mean_lifetime_H0)/total_persistence_H0 + 0.19186138)*log(potential_drop_V - 0.51786333)` |
| 20 | 7.758975e-02 | 0.0008 | `log(potential_drop_V + -0.49882606) * (((interface_cutoff_A - mean_lifetime_H0) * (((interface_cutoff_A * (betti_1 - Z_GDS_A)) - eps_eff_interfacial) / total_persistence_H0)) - -0.18428218)` | `(0.18428218 + (-eps_eff_interfacial + interface_cutoff_A*(-Z_GDS_A + betti_1))*(interface_cutoff_A - mean_lifetime_H0)/total_persistence_H0)*log(potential_drop_V - 0.49882606)` |

</details>

<details>
<summary><b>Run 10 (Seed: 51) — Best Equation: `0.0107*exp(interface_cutoff_A)`</b></summary>

| Complexity | Loss (MSE) | Score | Equation | Sympy Format |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1.764529e-01 | 0.0000 | `0.22878572` | `0.228785720000000` |
| 3 | 1.442878e-01 | 0.1006 | `interface_cutoff_A * 0.099092565` | `interface_cutoff_A*0.099092565` |
| 4 | 1.207259e-01 | 0.1783 | `exp(interface_cutoff_A) * 0.010703065` | `exp(interface_cutoff_A)*0.010703065` |
| 6 | 8.937860e-02 | 0.1503 | `potential_drop_V * (exp(interface_cutoff_A) * 0.0032284744)` | `potential_drop_V*exp(interface_cutoff_A)*0.0032284744` |
| 7 | 8.846629e-02 | 0.0103 | `log(potential_drop_V) * (exp(interface_cutoff_A) * 0.009680042)` | `0.009680042*exp(interface_cutoff_A)*log(potential_drop_V)` |
| 8 | 8.114009e-02 | 0.0864 | `exp((interface_cutoff_A + -2.5905592) * potential_drop_V) * 0.0038577993` | `exp(potential_drop_V*(interface_cutoff_A - 2.5905592))*0.0038577993` |
| 10 | 7.965676e-02 | 0.0092 | `betti_1 * (exp((interface_cutoff_A + -2.5740218) * potential_drop_V) * 5.6592526e-5)` | `betti_1*exp(potential_drop_V*(interface_cutoff_A - 2.5740218))*5.6592526e-5` |
| 12 | 7.845011e-02 | 0.0076 | `(betti_1 - Z_GDS_A) * (exp((interface_cutoff_A + -2.58418) * potential_drop_V) * 9.36889e-5)` | `(-Z_GDS_A + betti_1)*exp(potential_drop_V*(interface_cutoff_A - 2.58418))*9.36889e-5` |
| 14 | 7.835477e-02 | 0.0006 | `(exp((interface_cutoff_A + -2.5760155) * potential_drop_V) * ((betti_1 - Z_GDS_A) - HBonds_per_Interfacial_Water)) * 9.364848e-5` | `exp(potential_drop_V*(interface_cutoff_A - 2.5760155))*(-HBonds_per_Interfacial_Water - Z_GDS_A + betti_1)*9.364848e-5` |
| 15 | 7.816636e-02 | 0.0024 | `(exp(potential_drop_V) + (exp(potential_drop_V * (interface_cutoff_A + -2.609475)) * (betti_1 - Z_GDS_A))) * 0.00010300443` | `((-Z_GDS_A + betti_1)*exp(potential_drop_V*(interface_cutoff_A - 2.609475)) + exp(potential_drop_V))*0.00010300443` |
| 16 | 7.811642e-02 | 0.0006 | `(((exp((interface_cutoff_A + -2.5874188) * potential_drop_V) * 9.438293e-5) + -0.0034861637) * (betti_1 - Z_GDS_A)) + 0.14696437` | `(-Z_GDS_A + betti_1)*(exp(potential_drop_V*(interface_cutoff_A - 2.5874188))*9.438293e-5 - 0.0034861637) + 0.14696437` |
| 17 | 7.787824e-02 | 0.0031 | `9.2883914e-5 * (exp(eps_eff_interfacial - HBonds_per_Interfacial_Water) + ((betti_1 - Z_GDS_A) * exp(potential_drop_V * (interface_cutoff_A + -2.5830164))))` | `9.2883914e-5*((-Z_GDS_A + betti_1)*exp(potential_drop_V*(interface_cutoff_A - 2.5830164)) + exp(-HBonds_per_Interfacial_Water + eps_eff_interfacial))` |
| 19 | 7.778652e-02 | 0.0006 | `(exp(eps_eff_interfacial - HBonds_per_Interfacial_Water) + (exp((interface_cutoff_A + -2.5717638) * potential_drop_V) * ((betti_1 - Z_GDS_A) - HBonds_per_Interfacial_Water))) * 9.2001195e-5` | `((-HBonds_per_Interfacial_Water - Z_GDS_A + betti_1)*exp(potential_drop_V*(interface_cutoff_A - 2.5717638)) + exp(-HBonds_per_Interfacial_Water + eps_eff_interfacial))*9.2001195e-5` |

</details>

